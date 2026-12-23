"""Bounded Arabic/English command router. No generated code or shell access."""
import re
from .evidence import benchmark,explain
from .review import review

ALIASES={"pump":{"pump","المضخة","مضخة","الطلمبة"},"valve":{"valve","الصمام","صمام"},
         "cooler":{"cooler","المبرد","مبرد"},
         "accumulator":{"accumulator","المراكم","المجمع","مراكم"}}


def ask(question):
    if not isinstance(question,str) or len(question)>140:
        raise ValueError("Invalid question")
    words=re.findall(r'[^\W\d_]+|\d+',question.lower())
    ids=[int(w) for w in words if w.isdecimal()]
    heads=[k for k,v in ALIASES.items() if v.intersection(words)]
    modes=[k for k,v in {"cycle":{"cycle","دورة","الدورة"},"review":{"review","راجع","مراجعة"},
                          "benchmark":{"benchmark","metrics","أداء","اداء"}}.items() if v.intersection(words)]
    if len(modes)==1:
        if modes[0]=="cycle" and len(ids)==1 and not heads:
            return explain(ids[0])
        if len(heads)==1 and not ids:
            if modes[0]=="benchmark":
                return benchmark(heads[0])
            if modes[0]=="review":
                return review(heads[0])
    raise ValueError("Use cycle ID, review COMPONENT or metrics COMPONENT")
