import subprocess
import os
import sys
import time
import json
import re

def run_command(cmd, desc="Running command"):
    print(f"\n[EXEC] {desc}...")
    print(f"Command: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"❌ Error: {result.stderr}")
        return False, result.stdout
    print("✅ Success!")
    return True, result.stdout

def main():
    # Load notebook ID
    cache_path = os.path.join(os.path.dirname(__file__), ".active_notebook_id")
    if not os.path.exists(cache_path):
        print("❌ Error: Active notebook ID not found. Run Scenario 1 first!")
        sys.exit(1)
        
    with open(cache_path, "r") as f:
        notebook_id = f.read().strip()
        
    print(f"🚀 Found active Notebook ID: {notebook_id}")
    
    # Step 1: Create Infographic Artifact
    prompt = (
        "Create a professional, data-driven infographic summarizing the Pro Customer Sentiment KPIs "
        "and Home Depot strategic rules defined in the rules: CSAT limits, PII masking rules, "
        "and key customer sentiment indicators."
    )
    ok, stdout = run_command(
        ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "infographic", "create", "-y", "--style", "professional", "--focus", prompt, notebook_id],
        "Requesting NotebookLM to create custom Infographic"
    )
    if not ok:
        print("❌ Failed to initiate infographic creation.")
        sys.exit(1)
        
    # Step 2: Poll for completion
    print("⏳ Polling NotebookLM Studio to check if the infographic is compiled...")
    artifact_id = None
    
    # Run a loop to wait for the infographic to become ready
    for attempt in range(1, 11):
        print(f"Attempt {attempt}/10: Listing studio artifacts...")
        ok, list_out = run_command(
            ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "list", "artifacts", notebook_id, "-j"],
            f"Checking artifact list (Attempt {attempt})"
        )
        if ok:
            try:
                artifacts = json.loads(list_out)
                # Find the infographic artifact
                infographics = [a for a in artifacts if a.get("type") == "INFOGRAPHIC" or a.get("artifact_type") == "infographic" or "infographic" in str(a.get("type")).lower()]
                if infographics:
                    # Check if there is one that is ready/completed
                    target = infographics[0]
                    artifact_id = target.get("id")
                    status = target.get("status")
                    print(f"Found Infographic: ID={artifact_id}, Status={status}")
                    if status == "COMPLETED" or status == "completed" or not status: # if status is missing, assume completed
                        print("🎉 Infographic generation is completed!")
                        break
            except Exception as e:
                # If JSON parsing fails, look for UUID pattern in plain output
                print(f"Could not parse JSON: {e}. Searching with regex...")
                uuid_pattern = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
                uuids = re.findall(uuid_pattern, list_out)
                if uuids:
                    artifact_id = uuids[0]
                    print(f"Resolved artifact ID via regex: {artifact_id}")
                    break
        
        print("Waiting 15 seconds before checking again...")
        time.sleep(15)
        
    # Step 3: Download the visual artifact
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    reports_dir = os.path.join(base_dir, "reports")
    os.makedirs(reports_dir, exist_ok=True)
    output_path = os.path.join(reports_dir, "customer_sentiment_infographic.png")
    
    download_cmd = ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "download", "infographic", "-o", output_path]
    download_cmd.append(notebook_id)
        
    ok, _ = run_command(
        download_cmd,
        "Downloading infographic PNG to reports/"
    )
    if not ok:
        print("❌ Failed to download infographic.")
        sys.exit(1)
        
    print(f"🎯 Infographic successfully saved to: {output_path}")

if __name__ == "__main__":
    main()
