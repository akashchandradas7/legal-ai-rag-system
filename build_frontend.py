import subprocess

def run():
    print("Running npm install...")
    proc = subprocess.Popen(
        "npm install --no-fund --no-audit --legacy-peer-deps", 
        shell=True, 
        cwd="frontend",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    for line in proc.stdout:
        print(line, end="")
    proc.wait()
    print("NPM Install Exit Code:", proc.returncode)

    if proc.returncode == 0:
        print("Running npm run build...")
        proc2 = subprocess.Popen(
            "npm run build", 
            shell=True, 
            cwd="frontend",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        for line in proc2.stdout:
            print(line, end="")
        proc2.wait()
        print("Build Exit Code:", proc2.returncode)

if __name__ == "__main__":
    run()
