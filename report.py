import subprocess
import os

def reports(word, log):
    os.stat(log)

    if os.path.isdir(log):
        raise IsADirectoryError(f"{log} is a directory not a readable file!")
    else:
        output = subprocess.run(["grep", "-i", "-e", f"{word}", f"{log}"], 
                                capture_output=True, text=True)        
        if output.returncode == 2:
            raise OSError(output.stderr.strip())

        return output.stdout.splitlines()
