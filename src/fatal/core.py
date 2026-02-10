"""Fatal Strategies Engine"""
import json,random

class FatalEngine:
    STRATEGIES={
        "ecstasy":{"definition":"Going beyond the limit into pure form",
                   "example":"Media becomes more media than media — pure spectacle",
                   "principle":"Systems pushed to extremes become their own parody"},
        "obesity":{"definition":"Excessive growth that leads to implosion",
                   "example":"Information obesity — too much data, no meaning",
                   "principle":"Excess destroys from within"},
        "obscenity":{"definition":"Total visibility that eliminates mystery",
                     "example":"Reality TV makes everything visible, nothing real",
                     "principle":"When nothing is hidden, nothing is revealed"},
        "fascination":{"definition":"Attraction to the void, the fatal",
                       "example":"The masses fascinated by catastrophe coverage",
                       "principle":"We are drawn to what destroys meaning"},
        "vertigo":{"definition":"The dizzying loss of reference points",
                   "example":"Virtual reality dissolving real/unreal boundary",
                   "principle":"Without ground, everything floats equally"},
    }
    
    def analyze_strategy(self,strategy):
        return self.STRATEGIES.get(strategy,{})
    
    def diagnose_system(self,system_state):
        symptoms=[]
        if system_state.get("growth_rate",0)>80: symptoms.append("obesity")
        if system_state.get("transparency",0)>70: symptoms.append("obscenity")
        if system_state.get("speed",0)>90: symptoms.append("ecstasy")
        if system_state.get("spectacle",0)>60: symptoms.append("fascination")
        return {"symptoms":symptoms,"prognosis":"fatal" if len(symptoms)>2 else "critical" if symptoms else "stable",
                "prescription":"Slow down. Introduce opacity. Embrace silence."}
    
    def generate_fatal_aphorism(self):
        aphorisms=[
            "The fatal is not the catastrophic — it is the logical conclusion of every system.",
            "Every system produces its own way of disappearing.",
            "The worse things get, the more perfectly they conform to their own logic.",
        ]
        return random.choice(aphorisms)
