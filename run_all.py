import os

def run_behave(feature=None):
    cmd = "behave"
    if feature:
        cmd += f" features/{feature}"
    os.system(cmd)

if __name__ == "__main__":
    run_behave("login")
