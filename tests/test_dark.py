import sys; sys.path.insert(0,'.')
from agents import Planner,Builder,Checker,run
def test_plan(): assert len(Planner().plan("x"))==3
def test_build(): assert Builder().build(["a"])["status"]=="built"
def test_check(): assert Checker().check({"status":"built","features":1})
def test_run(): assert run("app")["passed"]
