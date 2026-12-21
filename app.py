from agents import run
if __name__=="__main__":
    import sys,json; print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else "demo app"),indent=2))



