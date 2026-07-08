import subprocess
import re
import os
import sys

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
    # Step 1: Diagnose connection
    ok, stdout = run_command(
        ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "doctor"],
        "Diagnosing NotebookLM MCP Connection"
    )
    if not ok:
        print("❌ Cannot proceed: NotebookLM MCP Doctor diagnostic failed.")
        sys.exit(1)
    
    # Step 2: Create Notebook
    ok, stdout = run_command(
        ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "notebook", "create", "B2B Customer Sentiment & Strategic Trends Workspace"],
        "Creating new Google NotebookLM Workspace"
    )
    if not ok:
        print("❌ Failed to create notebook.")
        sys.exit(1)
    
    # Extract notebook UUID from stdout. Usually matches a UUID pattern.
    uuid_pattern = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
    uuids = re.findall(uuid_pattern, stdout)
    if not uuids:
        # Fallback list notebooks to find the created one if UUID not printed directly
        print("Could not parse UUID directly from create output. Listing notebooks to find the matching one...")
        ok, stdout_list = run_command(
            ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "notebook", "list"],
            "Listing all notebooks"
        )
        uuids = re.findall(uuid_pattern, stdout_list)
        if not uuids:
            print("❌ Failed to resolve notebook ID.")
            sys.exit(1)
    
    notebook_id = uuids[0]
    print(f"🚀 Workspace Notebook resolved: ID = {notebook_id}")
    
    # Cache notebook_id for scenarios 2 & 3
    cache_path = os.path.join(os.path.dirname(__file__), ".active_notebook_id")
    with open(cache_path, "w") as f:
        f.write(notebook_id)
    print(f"Cached Notebook ID to {cache_path}")
    
    # Step 3: Add Sources
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    rules_path = os.path.join(base_dir, "bac-ai-native-workshop", "session2_notebooklm", "strategic_business_rules.md")
    dict_path = os.path.join(base_dir, "bac-ai-native-workshop", "session2_notebooklm", "data_dictionary.md")
    
    for label, path in [("Strategic Rules", rules_path), ("Data Dictionary", dict_path)]:
        if not os.path.exists(path):
            print(f"❌ Error: Path does not exist: {path}")
            sys.exit(1)
        ok, _ = run_command(
            ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "source", "add", notebook_id, "--file", path, "--wait"],
            f"Uploading source: {label}"
        )
        if not ok:
            print(f"❌ Failed to upload source: {label}")
            sys.exit(1)
            
    # Step 4: Grounded query for Data Contract
    prompt = (
        "Dựa trên file data_dictionary.md và strategic_business_rules.md, hãy tạo một Data Contract "
        "chuẩn Markdown quy định cụ thể định dạng và kiểu làm sạch dữ liệu cho các trường rating "
        "(phải nằm trong khoảng 1-5), email và name (bắt buộc che PII), và xử lý phản hồi rỗng (feedback_text)."
    )
    ok, query_out = run_command(
        ["uvx", "--from", "notebooklm-mcp-cli", "nlm", "query", "notebook", notebook_id, prompt],
        "Synthesizing Grounded Data Contract Spec from NotebookLM"
    )
    if not ok:
        print("❌ Failed to query Data Contract.")
        sys.exit(1)
        
    import json
    text_out = query_out.strip()
    try:
        data = json.loads(text_out)
        if isinstance(data, dict) and "answer" in data:
            text_out = data["answer"]
    except Exception:
        pass

    contract_path = os.path.join(os.path.dirname(__file__), "schema_contract.md")
    with open(contract_path, "w") as f:
        f.write(text_out)
    print(f"📝 Successfully generated Data Contract at: {contract_path}")

if __name__ == "__main__":
    main()
