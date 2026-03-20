import os
import re
from genai.estimator import estimate_task
from genai.evaluator import evaluate_estimate

def sanitize_filename(text):
    # Cleans the filename for the report
    return re.sub(r'[^\w\s-]', '', text).replace(' ', '_').lower()[:30]

def main():
    input_dir = "input_tickets"
    report_dir = "analysis_reports"
    
    # Ensure directories exist
    os.makedirs(report_dir, exist_ok=True)
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)
        print(f"Created {input_dir}. Please add .txt files there.")
        return

    # 1. BATCH SCANNING: Identify all .txt files
    files = [f for f in os.listdir(input_dir) if f.endswith(".txt")]
    
    if not files:
        print("No tickets found in 'input_tickets/'. Add some .txt files to test.")
        return

    print(f" Batch Processing: Found {len(files)} tickets.\n")

    for file_name in files:
        # Read the ticket content
        with open(os.path.join(input_dir, file_name), "r") as f:
            ticket_content = f.read().strip()

        if not ticket_content:
            continue

        print(f" Analyzing: {file_name}...")
        
        # 2. GENERATION (RAG + LLM)
        prediction = estimate_task(ticket_content)
        
        # 3. EVALUATION (Target 4 Framework)
        report_meta = evaluate_estimate(prediction)
        
        # 4. PERSISTENCE: Save unique report
        report_filename = f"report_{file_name.replace('.txt', '.md')}"
        report_path = os.path.join(report_dir, report_filename)
        
        final_output = f"""# AGENTIC ESTIMATION REPORT
## Source Ticket: {file_name}
---
### [QUALITY AUDIT]
- **Score:** {report_meta['score']}
- **Status:** {report_meta['status']}
- **Metrics:** {report_meta['details']}

---
### [ESTIMATION]
{prediction}
"""

        with open(report_path, "w") as f:
            f.write(final_output)
        
        print(f" Generated: {report_path}\n")

if __name__ == "__main__":
    main()