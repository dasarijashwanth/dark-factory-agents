"""Dark Factory: 3 coding agents plan, build, check."""
class Planner:
    def plan(self, goal): return [f"design:{goal}", f"build:{goal}", f"test:{goal}"]
class Builder:
    def build(self, steps): return {"steps":steps,"status":"built","features":len(steps)}
class Checker:
    def check(self, artifact): return artifact["status"]=="built" and artifact["features"]>0
def run(goal):
    p=Planner().plan(goal); a=Builder().build(p); ok=Checker().check(a)
    return {"goal":goal,"plan":p,"artifact":a,"passed":ok}
