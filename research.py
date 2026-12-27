"""WASL fictional classroom experiment aggregation. Standard library only.

The same derived seed set is used across abstract simulated strategies. No
real device communication, location, telemetry, radio model or dispatch.
"""
from __future__ import annotations
import copy
import csv
import io
import math
import random
import statistics

STRATEGIES=("direct","store_forward","adaptive")
STRATEGY_LABELS={"direct":("Direct (toy model)","مباشر (نموذج افتراضي)"),
                 "store_forward":("Store/forward (toy model)","تخزين وإعادة تمرير (نموذج افتراضي)"),
                 "adaptive":("Adaptive (toy model)","تكيفي (نموذج افتراضي)")}
METRICS={
    "delivery_success":("Delivered-message share","نسبة الرسائل المسلمة","%"),
    "mean_delivery_minutes":("Mean observed delivery delay","متوسط تأخير التسليم المرصود","min"),
    "p95_delivery_minutes":("Within-run delivery delay P95 (delivered only)","المئين 95 لتأخير التسليم داخل التشغيل (للمسلمة)","min"),
    "energy_used":("Synthetic energy used","الطاقة الافتراضية المستخدمة","model units"),
    "energy_remaining":("Synthetic energy remaining","الطاقة الافتراضية المتبقية","model units"),
    "urgent_undelivered":("Critical/high-priority messages undelivered","الرسائل ذات الأولوية الحرجة أو المرتفعة غير المسلمة","count"),
    "availability":("Mean fictional device availability","متوسط توفر الأجهزة الافتراضية","%"),
    "mean_outage_recovery_minutes":("Mean completed outage duration","متوسط مدة الانقطاع المكتمل","min"),
    "outage_recovery_count":("Completed outage observations","ملاحظات الانقطاع المكتمل","count"),
    "outage_recovery_censored":("Censored outage episodes","حالات الانقطاع غير المكتملة عند نهاية الرصد","count"),
    "outage_observation_fraction":("Share of outages observed complete","حصة حالات الانقطاع المكتملة المرصودة","fraction"),
    "delivered":("Delivered messages","الرسائل المسلمة","count"),
    "total_messages":("Total generated messages","إجمالي الرسائل المولدة","count"),
    "dropped":("Dropped messages","الرسائل المسقطة","count"),
    "pending":("Pending messages","الرسائل المعلقة","count"),
    "duplicates_suppressed":("Duplicate events suppressed","الأحداث المكررة المكبوحة","count"),
    "acknowledged":("Fictional receipt events","أحداث الاستلام الافتراضية","count"),
    "online_devices":("Available devices at horizon","الأجهزة المتوفرة عند نهاية الرصد","count"),
    "total_devices":("Total fictional devices","إجمالي الأجهزة الافتراضية","count"),
    "queued_copies":("Message copies queued at horizon","نسخ الرسائل في الطوابير عند نهاية الرصد","count"),
}
PRIMARY=("delivery_success","mean_delivery_minutes","p95_delivery_minutes","energy_used","urgent_undelivered",
         "availability","mean_outage_recovery_minutes","outage_recovery_count","outage_recovery_censored","outage_observation_fraction")
LIMITATIONS=[
    "Fictional civilian classroom simulation only. No actual device, network, radio, location, telemetry, emergency service or dispatch is contacted or measured.",
    "Range is an abstract model adjacency parameter, not distance, real-world coverage or signal performance. Energy units are dimensionless, not battery chemistry, joules or measured power.",
    "All strategies use the same derived seeds for exogenous synthetic conditions. Internal policy paths can differ; paired seeds are not proof of identical draws.",
    "Two-sided 95% Student-t intervals describe the simulated mean across replications under current assumptions, not real-world uncertainty. They can extend beyond natural metric bounds.",
    "Delivery delay measures delivered messages only; a run with no deliveries has null delay. A mean of per-run P95 values is not the pooled 95th percentile of all deliveries.",
    "Urgent undelivered is the count of critical/high-priority messages not delivered by the simulated horizon, including pending and dropped messages. No claim about actual emergency priority or protection is implied.",
    "Outage recovery duration covers completed fictional episodes only. Censored episodes are counted separately; no completed outage gives null, not zero. Availability is the engine's fictional mean device availability, not real network reliability.",
    "Strategy results illustrate toy-model trade-offs, not operational communication or emergency-policy recommendations. Human review and separate independent validation are required.",
]
LIMITATIONS_AR=[
    "محاكاة تعليمية مدنية افتراضية فقط. لا يتصل النموذج بجهاز أو شبكة أو جهاز راديو أو موقع أو قياسات فعلية أو خدمة طوارئ ولا يقيس أياً منها.",
    "النطاق معامل تجاور تجريدي وليس مسافة أو تغطية حقيقية أو أداء إشارة. وحدات الطاقة بلا أبعاد وليست كيمياء بطاريات أو جول أو طاقة مقاسة.",
    "تستخدم السياسات نفس البذور المشتقة للحالات الاصطناعية الخارجية؛ قد تختلف مسارات السياسات الداخلية والبذور المقترنة لا تثبت تماثل السحوبات.",
    "فترات ثقة ستودنت 95% ثنائية الطرف تصف متوسط المحاكاة عبر التكرارات وفق الافتراضات الحالية وليس عدم اليقين الحقيقي؛ قد تتجاوز الحدود الطبيعية للمؤشر.",
    "يقيس تأخير التسليم الرسائل المسلّمة فقط؛ عند عدم التسليم يكون التأخير غير متاح. ومتوسط المئين 95 لكل تشغيل ليس المئين 95 المجمع لكل الرسائل.",
    "الرسائل العاجلة غير المسلمة هي الرسائل الحرجة أو المرتفعة التي لم تسلم بنهاية المحاكاة بما يشمل المعلقة والمسقطة؛ لا يدل ذلك على أولوية أو حماية فعلية.",
    "مدة التعافي من الانقطاع تشمل الحالات الافتراضية المكتملة فقط؛ تُعد الحالات غير المكتملة منفصلة. غياب انقطاع مكتمل يعني قيمة غير متاحة لا صفراً. التوفر هو متوسط توفر الأجهزة الافتراضية لا موثوقية شبكة فعلية.",
    "النتائج مفاضلات لنموذج تعليمي وليست توصيات تشغيلية للاتصال أو الطوارئ؛ المراجعة البشرية والتحقق المستقل مطلوبان.",
]
_T95=(0,12.706,4.303,3.182,2.776,2.571,2.447,2.365,2.306,2.262,2.228,2.201,
      2.179,2.160,2.145,2.131,2.120,2.110,2.101,2.093,2.086,2.080,2.074,2.069,
      2.064,2.060,2.056,2.052,2.048,2.045,2.042)

def _int(v,label,lo,hi):
    if type(v) is not int or not lo<=v<=hi:raise ValueError(f"{label} must be an integer in [{lo}, {hi}].")
    return v

def _numeric(v):
    return float(v) if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) else None

def _quantile(x,p):
    pos=(len(x)-1)*p;lo=math.floor(pos);hi=math.ceil(pos)
    return x[lo]+(x[hi]-x[lo])*(pos-lo)

def interval(values):
    x=sorted(n for v in values if (n:=_numeric(v)) is not None)
    if not x:return {"n":0,"mean":None,"low":None,"high":None,"p50":None,"p95":None}
    n=len(x);mean=statistics.mean(x);low=high=None
    if n>1:
        df=n-1;z=1.959963984540054
        critical=_T95[df] if df<=30 else z+(z**3+z)/(4*df)+(5*z**5+16*z**3+3*z)/(96*df*df)
        margin=critical*statistics.stdev(x)/math.sqrt(n);low=mean-margin;high=mean+margin
    return {"n":n,"mean":mean,"low":low,"high":high,"p50":_quantile(x,.5),"p95":_quantile(x,.95)}

def _seeds(seed,runs):
    r=random.Random(seed);out=[];seen=set()
    while len(out)<runs:
        x=r.getrandbits(32)
        if x not in seen:out.append(x);seen.add(x)
    return out

def _config(config):
    from simulator import default_config,validate
    if config is not None and not isinstance(config,dict):raise ValueError("Config must be an object.")
    c=default_config()
    if config:c.update(copy.deepcopy(config))
    return validate(c)

def _strategies(selected):
    if selected is None:return list(STRATEGIES)
    if not isinstance(selected,(tuple,list)) or not selected or any(not isinstance(s,str) or s not in STRATEGIES for s in selected):
        raise ValueError("Choose one or more known fictional strategies.")
    if len(set(selected))!=len(selected):raise ValueError("Duplicate strategy.")
    return list(selected)

def _row(metrics,strategy,seed,trial):
    if not isinstance(metrics,dict):raise ValueError("Simulator did not return metric values.")
    row={"strategy":strategy,"seed":seed,"trial":trial}
    for k in METRICS:
        if k=="outage_observation_fraction":
            observed=_numeric(metrics.get("outage_recovery_count"));censored=_numeric(metrics.get("outage_recovery_censored"))
            row[k]=observed/(observed+censored) if observed is not None and censored is not None and observed+censored>0 else None
        else:row[k]=_numeric(metrics.get(k))
    if row["total_messages"]==0:row["delivery_success"]=None
    if row["delivered"]==0:
        row["mean_delivery_minutes"]=row["p95_delivery_minutes"]=None
    if row["outage_recovery_count"]==0:row["mean_outage_recovery_minutes"]=None
    counts=[row[k] for k in ("total_messages","delivered","pending","dropped")]
    row["message_count_consistent"]=(counts[0]==sum(counts[1:])) if all(x is not None for x in counts) else None
    return row

def run_experiment(config=None,runs=20,seed=42,strategies=None):
    """Run matched seeds through each selected toy communication strategy."""
    from simulator import simulate_metrics
    runs=_int(runs,"Runs",1,100);seed=_int(seed,"Seed",0,2**32-1)
    base=_config(config);chosen=_strategies(strategies);seeds=_seeds(seed,runs);rows=[]
    for strategy in chosen:
        for trial,s in enumerate(seeds,1):
            c=copy.deepcopy(base);c.update(strategy=strategy,seed=s)
            rows.append(_row(simulate_metrics(c),strategy,s,trial))
    by={s:[r for r in rows if r["strategy"]==s] for s in chosen}
    summary={s:{k:interval(r.get(k) for r in by[s]) for k in METRICS} for s in chosen}
    reference="direct" if "direct" in chosen else chosen[0]
    paired={}
    for s in chosen:
        if s==reference:continue
        paired[s]={k:interval(a[k]-b[k] if a[k] is not None and b[k] is not None else None for a,b in zip(by[s],by[reference])) for k in METRICS}
    integrity={s:{"passed":sum(r["message_count_consistent"] is True for r in by[s]),
                  "failed":sum(r["message_count_consistent"] is False for r in by[s]),
                  "unknown":sum(r["message_count_consistent"] is None for r in by[s])} for s in chosen}
    return {"type":"fictional_communication_experiment","seed":seed,"runs":runs,"seeds":seeds,"config":base,
            "strategies":chosen,"summary":summary,"rows":rows,"reference":reference,"paired_differences":paired,
            "message_integrity":integrity,"primary_metrics":list(PRIMARY),
            "limitations":list(LIMITATIONS),"limitations_ar":list(LIMITATIONS_AR)}

def export_csv(result):
    """Raw trial-level values with blank missing observations."""
    if not isinstance(result,dict) or not isinstance(result.get("rows"),list):raise ValueError("Supply a completed experiment.")
    fields=["strategy","seed","trial",*METRICS,"message_count_consistent"]
    buffer=io.StringIO(newline="");writer=csv.DictWriter(buffer,fields,extrasaction="ignore");writer.writeheader()
    for row in result["rows"]:
        if not isinstance(row,dict) or row.get("strategy") not in STRATEGIES:raise ValueError("Invalid trial row.")
        clean={k:row.get(k) for k in fields}
        for k,v in clean.items():
            if k!="strategy" and v is not None and not isinstance(v,(bool,int,float)):raise ValueError("Invalid trial value.")
        writer.writerow(clean)
    return buffer.getvalue()

experiment=run_experiment
csv_export=export_csv

def _clean(value):
    import json
    if isinstance(value,(dict,list,tuple)):value=json.dumps(value,ensure_ascii=False,sort_keys=True)
    return str(value if value is not None else "").replace("\\","\\\\").replace("|","\\|").replace("\n"," ").replace("\r"," ").replace("<","&lt;").replace(">","&gt;")

def _fmt(v,ar=False):
    n=_numeric(v)
    return ("غير متاح" if ar else "unavailable") if n is None else f"{n:,.4f}".rstrip("0").rstrip(".")

def _table(headers,rows):
    return ["| "+" | ".join(_clean(v) for v in headers)+" |","| "+" | ".join("---" for _ in headers)+" |",
            *("| "+" | ".join(_clean(v) for v in row)+" |" for row in rows)]

def _ci(v,ar):
    return _fmt(v.get("low"),ar)+" – "+_fmt(v.get("high"),ar)

def report(experiment,selected=None):
    """Return bilingual Markdown from actual completed synthetic trial rows.
    Optional second parameter supports callers passing (config,experiment);
    the experiment's recorded configuration is authoritative.
    """
    if selected is not None:experiment=selected
    if not isinstance(experiment,dict) or not isinstance(experiment.get("summary"),dict):raise ValueError("Run a fictional experiment before reporting.")
    summary=experiment["summary"];out={}
    for ar in (False,True):
        t=lambda en,ara:ara if ar else en
        label=lambda s:STRATEGY_LABELS.get(s,(s,s))[int(ar)]
        lines=[t("# WASL | وصل — Classroom communications research report","# وصل | WASL — تقرير بحث الاتصال التعليمي"),"",
               "> "+t("Independent fictional civilian exercise. Not an operational communications, radio, emergency prioritisation or dispatch recommendation.",
                        "تمرين مدني افتراضي مستقل. ليس توصية تشغيلية للاتصالات أو الراديو أو تحديد أولويات الطوارئ أو إرسال الاستجابة."),"",
               t("## Experiment configuration","## إعداد التجربة"),"",
               f"{t('Master seed','البذرة الرئيسة')}: {_clean(experiment.get('seed'))}  ",
               f"{t('Replications per strategy','التكرارات لكل سياسة')}: {_clean(experiment.get('runs'))}  ",
               f"{t('Derived seeds','البذور المشتقة')}: {_clean(experiment.get('seeds'))}  ",
               f"{t('Recorded toy-model settings','إعدادات النموذج التعليمي المسجلة')}: {_clean(experiment.get('config'))}","",
               t("Synthetic topology, generated messages and model energy are abstractions, not real network measurements or settings.",
                 "الهيكل والرسائل المولدة والطاقة الافتراضية تجريدات وليست قياسات أو إعدادات لشبكات حقيقية."),"",
               t("## Observed strategy outcomes","## نتائج السياسات المرصودة"),"",
               t("Actual simulation results. Mean and approximate two-sided 95% Student-t intervals; unavailable duration values are not zero.",
                 "نتائج المحاكاة الفعلية. المتوسط وفترات ثقة ستودنت تقريبية 95% ثنائية الطرف؛ المدد غير المتاحة ليست صفراً."),""]
        rows=[]
        for s,stats in summary.items():
            for k,labels in METRICS.items():
                v=stats.get(k)
                if not isinstance(v,dict):continue
                rows.append([label(s),labels[int(ar)],labels[2],_fmt(v.get("mean"),ar),_ci(v,ar),_fmt(v.get("p50"),ar),_fmt(v.get("p95"),ar),v.get("n")])
        lines+=_table([t("Strategy","السياسة"),t("Measure","المؤشر"),t("Unit","الوحدة"),t("Mean","المتوسط"),t("95% interval","فترة 95%"),"P50","P95","n"],rows)
        ref=experiment.get("reference")
        lines+=["",t("## Paired-seed comparison","## المقارنة بالبذور المقترنة"),"",
                f"{t('Reference','المرجع')}: {_clean(label(ref) if ref else t('not selected','غير محدد'))}",
                "",t("Difference = selected strategy minus reference within equal trial seed. Positive is not necessarily better; examine trade-offs and missing observations.",
                     "الفرق هو السياسة المختارة ناقص المرجع داخل البذرة نفسها. الفرق الموجب لا يعني بالضرورة تحسناً؛ افحص المفاضلات والقيم غير المرصودة."),""]
        delta=[]
        for s,stats in (experiment.get("paired_differences") or {}).items():
            for k in PRIMARY:
                v=stats.get(k) or {}
                delta.append([label(s),METRICS[k][int(ar)],_fmt(v.get("mean"),ar),_ci(v,ar),v.get("n")])
        if delta:lines+=_table([t("Strategy","السياسة"),t("Measure","المؤشر"),t("Mean difference","متوسط الفرق"),t("95% interval","فترة 95%"),"n"],delta)
        else:lines += [t("No strategy comparator supplied.","لم تُقدم سياسة بديلة للمقارنة.")]
        lines+=["",t("## Message accounting checks","## اختبارات محاسبة الرسائل"),"",
                t("Generated messages equal delivered + dropped + pending, as a model bookkeeping check only.",
                  "عدد الرسائل المولدة يساوي المسلمة والمسقطة والمعلقة كاختبار محاسبي للنموذج فقط."),""]
        lines+=_table([t("Strategy","السياسة"),t("Passed","ناجح"),t("Failed","فاشل"),t("Unknown","غير محدد")],[(label(s),v.get("passed"),v.get("failed"),v.get("unknown")) for s,v in (experiment.get("message_integrity") or {}).items()])
        lines+=["",t("## Interpretation and reproducibility","## التفسير وقابلية التكرار"),"",
                t("Consider the observed trade-offs among delivered share, conditional delay, model energy, undelivered urgent count and device availability. Do not infer safer real communications or operational superiority from a toy model. Retain seeds, configuration and raw rows for repeatable research.",
                  "انظر إلى المفاضلات المرصودة بين نسبة التسليم والتأخير المشروط والطاقة الافتراضية والرسائل العاجلة غير المسلمة وتوفر الأجهزة. لا تستنتج اتصالات حقيقية أكثر أماناً أو تفوقاً تشغيلياً من نموذج تعليمي. احتفظ بالبذور والإعداد والصفوف الخام لتكرار البحث."),"",
                t("## Research limitations","## حدود البحث"),""]
        lines+=["- "+x for x in (LIMITATIONS_AR if ar else LIMITATIONS)]
        out["ar" if ar else "en"]="\n".join(lines)+"\n"
    return out

generate_report=report
