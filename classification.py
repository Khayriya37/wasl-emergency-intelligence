"""WASL bilingual lexical classifier for fictional civilian communication.

This classifies text cues, not people, actual emergencies or medical acuity.
It does not contact, dispatch, plan routes, diagnose or instruct. Every label
is a research suggestion requiring fictional human review; no language model.
"""
from __future__ import annotations
import re
import unicodedata

CATEGORIES=("medical","rescue","resource","safety","routine")
PRIORITIES=("low","normal","high","critical")
CATEGORY_LABELS={"medical":("Medical cue","مؤشر طبي"),"rescue":("Rescue cue","مؤشر إنقاذ"),
                 "resource":("Resource cue","مؤشر موارد"),"safety":("Safety cue","مؤشر سلامة"),
                 "routine":("Routine / unclear","اعتيادي / غير واضح")}
PRIORITY_LABELS={"critical":("Critical cue","مؤشر حرج"),"high":("High cue","مؤشر مرتفع"),
                 "normal":("Normal cue","مؤشر اعتيادي"),"low":("Low cue","مؤشر منخفض")}

# Phrases are transparent demonstration rules, not validated triage criteria.
RULES=(
    ("medical","critical","en",("cannot breathe","can't breathe","cant breathe","not breathing","stopped breathing","unconscious","severe bleeding","critical injury")),
    ("medical","high","en",("medical emergency","medical assistance","medical help","ambulance","injured","injury","medical aid","patient","first aid")),
    ("medical","critical","ar",("لا يتنفس","ما يتنفس","صعوبة التنفس","فاقد الوعي","فاقدة الوعي","نزيف شديد","اصابة خطيرة","إصابة خطيرة")),
    ("medical","high","ar",("حالة طبية طارئة","طوارئ طبية","إسعاف","اسعاف","الإسعاف","مساعدة طبية","مساعدة طبيه","مصاب","مصابة","المصاب","إصابة","اصابة","إصابات","اصابات","مريض","مريضة","اسعافات اولية")),
    ("rescue","critical","en",("person trapped","people trapped","trapped","cannot escape","immediate rescue","urgent rescue","stuck in flood")),
    ("rescue","high","en",("rescue","evacuation","evacuate","stranded","missing person","rescue team")),
    ("rescue","critical","ar",("محاصر","محاصرة","محاصرين","عالق","عالقة","عالقين","لا يمكن الخروج","ما اقدر اطلع","إنقاذ عاجل","انقاذ عاجل")),
    ("rescue","high","ar",("إنقاذ","انقاذ","الإنقاذ","إخلاء","اخلاء","مفقود","مفقودة","فريق الإنقاذ")),
    ("safety","critical","en",("active fire","building fire","fire","gas leak","collapsing building","immediate danger","dangerous flooding")),
    ("safety","high","en",("smoke","flooding","unsafe","hazard","warning","blocked entrance","safety concern")),
    ("safety","critical","ar",("حريق","الحريق","اندلاع حريق","تسرب غاز","انهيار مبنى","خطر فوري","خطر مباشر")),
    ("safety","high","ar",("دخان","الدخان","فيضان","فيضانات","تنبيه خطر","تحذير","غير آمن","غير امن","مدخل مغلق")),
    ("resource","high","en",("no drinking water","water shortage","food shortage","urgent supplies","urgent shelter","no power","medical supplies")),
    ("resource","normal","en",("water","food","supplies","shelter","battery","power","resources","blankets","charging")),
    ("resource","high","ar",("نقص المياه","لا يوجد ماء للشرب","نقص الطعام","نقص الغذاء","مأوى عاجل","امدادات عاجلة","إمدادات عاجلة","مستلزمات طبية")),
    ("resource","normal","ar",("ماء","مياه","المياه","طعام","غذاء","مأوى","بطارية","كهرباء","الكهرباء","موارد","بطانيات","شحن","مستلزمات")),
    ("routine","low","en",("status update","all safe","check in","routine update","test message","training message","received update")),
    ("routine","low","ar",("تحديث الحالة","الجميع بخير","الكل بخير","رسالة اختبار","رسالة تجريبية","تحديث اعتيادي","تم الاستلام","تم استلام التحديث")),
)

DISCLAIMER="Fictional exercise classification only. Not actual emergency triage, risk assessment, advice or dispatch. A human reviewer must interpret the message; ambiguity and missing details can change the label."
DISCLAIMER_AR="تصنيف لتمرين افتراضي فقط. ليس فرزاً طبياً أو تقييماً فعلياً للمخاطر أو نصيحة أو إرسالاً للاستجابة. يجب أن يفسر المراجع البشري الرسالة؛ قد يغير الغموض أو نقص التفاصيل التصنيف."

def _normalise(value):
    v=unicodedata.normalize("NFKC",value).casefold()
    v="".join(c for c in v if unicodedata.category(c)!="Mn")
    v=v.translate(str.maketrans({"أ":"ا","إ":"ا","آ":"ا","ٱ":"ا","ى":"ي","ة":"ه","ؤ":"و","ئ":"ي","ـ":"","’":"'","‘":"'"}))
    # Keep apostrophes for common English contraction, avoid substring matches.
    return " ".join(re.findall(r"[\w']+",v,flags=re.UNICODE))

def _tokens(value):return _normalise(value).split()

def _check_text(value,label,maxlen):
    if not isinstance(value,str) or not value.strip() or len(value)>maxlen or "\x00" in value:
        raise ValueError(f"{label} must be nonempty text up to {maxlen} characters.")
    return value

def classify(text,language="auto",override=None):
    """Deterministic category/priority cue suggestion, no dispatch/triage.
    language=auto|en|ar; all rules scan both scripts, so selected display
    language never hides a mixed-language safety cue. Human override requires
    a reason and retains the original result. Confidence is an uncalibrated
    lexical-coverage score, not probability, diagnosis or severity confidence.
    """
    text=_check_text(text,"Fictional message",2000)
    if language not in ("auto","en","ar"):raise ValueError("Choose auto, en or ar language.")
    normalized=_normalise(text);tokens=normalized.split()
    ar=bool(re.search(r"[\u0600-\u06FF]",text));en=bool(re.search(r"[a-zA-Z]",text))
    detected="mixed" if ar and en else ("ar" if ar else "en" if en else "unknown")
    evidence=[];seen=set()
    neg_words={"no","not","without","never","لا","ليس","ليست","لم","ما","غير","بدون"}
    for category,priority,lang,phrases in RULES:
        for phrase in phrases:
            p=_tokens(phrase);n=len(p)
            for idx in range(len(tokens)-n+1):
                if tokens[idx:idx+n]!=p:continue
                # Identical normalized aliases appear only once.
                key=(category,priority,idx,tuple(p))
                if key in seen:continue
                seen.add(key)
                neg=any(x in neg_words for x in tokens[max(0,idx-4):idx])
                evidence.append({"keyword":phrase,"normalized_keyword":" ".join(p),"category":category,
                                 "priority":priority,"language":lang,"word_index":idx+1,"negation_context":neg})
                break
    # Keep most specific phrase over exact overlapping same-category match;
    # retain other distinct category cues to expose ambiguity.
    evidence.sort(key=lambda e:(-PRIORITIES.index(e["priority"]),-len(e["normalized_keyword"].split()),e["word_index"],e["category"]))
    cleaned=[]
    for e in evidence:
        first=e["word_index"];last=first+len(e["normalized_keyword"].split())
        overlap=any(q["category"]==e["category"] and q["word_index"]<=first and q["word_index"]+len(q["normalized_keyword"].split())>=last and PRIORITIES.index(q["priority"])>=PRIORITIES.index(e["priority"]) for q in cleaned)
        if not overlap:cleaned.append(e)
    evidence=cleaned
    ambiguous=len({e["category"] for e in evidence if e["category"]!="routine"})>1
    negated=any(e["negation_context"] for e in evidence)
    if evidence:
        best=evidence[0];category=best["category"];priority=best["priority"]
        confidence=.78+min(.12,.03*(len(evidence)-1))
        if ambiguous:confidence-=.18
        if negated:confidence-=.20
        confidence=round(max(.15,min(.9,confidence)),2)
        terms=", ".join(e["keyword"] for e in evidence[:8])
        rationale=f"Matched {len(evidence)} defined lexical cue(s): {terms}. Highest configured cue selected; this does not establish a real emergency."
        rationale_ar=f"تطابق {len(evidence)} مؤشر لغوي محدد: {terms}. اختير المؤشر الأعلى وفق قواعد التجربة؛ لا يثبت هذا طارئاً حقيقياً."
    else:
        category="routine";priority="normal";confidence=.20
        rationale="No defined priority cue matched. Default normal/unclear; this does not establish safety."
        rationale_ar="لم يتطابق مؤشر أولوية محدد؛ التصنيف الافتراضي اعتيادي/غير واضح، ولا يثبت السلامة."
    flags=[]
    if not evidence:flags.append("unknown_vocabulary")
    if ambiguous:flags.append("multiple_categories")
    if negated:flags.append("possible_negation")
    if ambiguous or negated:
        uncertainty="Multiple or possibly negated cues detected. Do not downgrade a priority from wording alone; fictional human review must resolve the ambiguity."
        uncertainty_ar="رُصدت مؤشرات متعددة أو قد تكون منفية. لا تُخفض الأولوية اعتماداً على الصياغة وحدها؛ على المراجع البشري للتمرين حل الغموض."
    elif not evidence:
        uncertainty="No matched words is not proof that help is unnecessary. Unknown wording, dialect and missing context require review."
        uncertainty_ar="غياب الكلمات المطابقة لا يثبت عدم الحاجة للمساعدة. الصياغة غير المعروفة واللهجة ونقص السياق تتطلب المراجعة."
    else:
        uncertainty="Lexical demonstration rules cannot understand all negation, dialect, sarcasm, context or factual truth. The score is not a probability."
        uncertainty_ar="القواعد اللغوية التجريبية لا تفهم كل النفي أو اللهجات أو السخرية أو السياق أو صحة الوقائع. الدرجة ليست احتمالاً."
    result={"category":category,"priority":priority,"category_ar":CATEGORY_LABELS[category][1],"priority_ar":PRIORITY_LABELS[priority][1],
           "evidence":evidence,"rationale":rationale,"rationale_ar":rationale_ar,"confidence":confidence,
           "confidence_label":"limited" if confidence<.6 else "cue_match",
           "confidence_basis":"Uncalibrated lexical cue-coverage score; not probability or real acuity.",
           "uncertainty":uncertainty,"uncertainty_ar":uncertainty_ar,"uncertainty_flags":flags,
           "requires_review":True,"overridden":False,"language":language,"detected_language":detected,
           "disclaimer":DISCLAIMER,"disclaimer_ar":DISCLAIMER_AR,
           "original_category":category,"original_priority":priority,"override_reason":None,
           "decision_mode":"fictional_classification_only"}
    if override is not None:
        if not isinstance(override,dict) or not ("category" in override or "priority" in override):
            raise ValueError("Provide a fictional reviewer override category or priority and reason.")
        reason=_check_text(override.get("reason"),"Override reason",500)
        chosen_category=override.get("category",category);chosen_priority=override.get("priority",priority)
        if chosen_category not in CATEGORIES or chosen_priority not in PRIORITIES:raise ValueError("Invalid hypothetical override category or priority.")
        result.update(category=chosen_category,priority=chosen_priority,category_ar=CATEGORY_LABELS[chosen_category][1],
                      priority_ar=PRIORITY_LABELS[chosen_priority][1],overridden=True,override_reason=reason,
                      decision_mode="fictional_human_override")
    return result

classify_message=classify
