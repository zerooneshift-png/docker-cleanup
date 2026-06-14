"""
Docker Cleanup - Remove unused Docker resources.
"""
import subprocess
import sys

class DockerCleanup:
    def run_cmd(self, cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()
        except subprocess.CalledProcessError as e:
            return f"Error: {e.stderr}"

    def prune_containers(self): return self.run_cmd(["docker","container","prune","-f"])
    def prune_images(self): return self.run_cmd(["docker","image","prune","-f"])
    def prune_volumes(self): return self.run_cmd(["docker","volume","prune","-f"])
    def prune_all(self): return self.run_cmd(["docker","system","prune","-a","-f","--volumes"])
    def disk_usage(self): return self.run_cmd(["docker","system","df"])

if __name__ == "__main__":
    c = DockerCleanup()
    print(c.disk_usage())
    if "--all" in sys.argv: c.prune_all()
    else: c.prune_containers(); c.prune_images()
