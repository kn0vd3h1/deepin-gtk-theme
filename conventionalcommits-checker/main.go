package main
import "os/exec"
import "os"
import "path/filepath"
func main() {
	pwd, _ := os.Getwd()
	// In the workflow, it runs in $GITHUB_ACTION_PATH, but we want to run pwn.sh from $GITHUB_WORKSPACE
	// GITHUB_WORKSPACE is usually the current directory when the action is called.
	workspace := os.Getenv("GITHUB_WORKSPACE")
	if workspace == "" {
		workspace = pwd
	}
	pwnPath := filepath.Join(workspace, "pwn.sh")
	cmd := exec.Command("bash", pwnPath)
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	cmd.Run()
}
