"""Meeting transcript -> decisions, actions, risks, questions."""
from __future__ import annotations
import re
from dataclasses import dataclass, field

DECISION=re.compile(r"\b(decided|agreed|we will go with|approved|final decision)\b",re.I)
RISK=re.compile(r"\b(risk|blocked|blocker|delay|concern|might miss)\b",re.I)
ACTION=re.compile(r"^(?P<owner>[A-Z][a-z]+) will (?P<task>.+?)(?: by (?P<due>[A-Za-z]+day|tomorrow|\d{4}-\d{2}-\d{2}))?[.!]?$")
@dataclass
class Notes:
    decisions:list=field(default_factory=list); actions:list=field(default_factory=list)
    risks:list=field(default_factory=list); questions:list=field(default_factory=list)
    def markdown(self):
        def block(title,items,fmt=str):
            return f"## {title}\n" + ("\n".join(f"- {fmt(i)}" for i in items) or "- None") + "\n"
        return ("# Meeting summary\n\n"+block("Decisions",self.decisions)
                +block("Action items",self.actions,lambda a:f"**{a['owner']}**: {a['task']}"+(f" (by {a['due']})" if a['due'] else ""))
                +block("Risks",self.risks)+block("Open questions",self.questions))

def analyse(transcript:str)->Notes:
    notes=Notes()
    for raw in transcript.strip().splitlines():
        line=re.sub(r"^[A-Za-z ]+:\s*","",raw.strip())
        if not line: continue
        m=ACTION.match(line)
        if m: notes.actions.append(m.groupdict())
        elif DECISION.search(line): notes.decisions.append(line)
        elif RISK.search(line): notes.risks.append(line)
        elif line.endswith("?"): notes.questions.append(line)
    return notes

DEMO="""Merhan: We decided to launch the RAG assistant next week.
Sara: Merhan will prepare the demo data by Thursday.
Omar: There is a risk the API keys arrive late.
Sara: Omar will confirm the budget by tomorrow.
Merhan: Who owns the final review?"""
if __name__=="__main__":
    print(analyse(DEMO).markdown())
