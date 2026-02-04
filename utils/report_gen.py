from fpdf import FPDF
import pandas as pd
import tempfile

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'ESG AI Compliance Checker - Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_report(business_name, score_data, gap_data, recommendations):
    pdf = PDF()
    pdf.add_page()
    pdf.set_font('Arial', '', 11)
    
    # Title Section
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, f"Compliance Report: {business_name}", 0, 1)
    pdf.ln(5)
    
    # Executive Summary (Ebook intro)
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, "1. Executive Summary & Vision", 0, 1)
    pdf.set_font('Arial', '', 10)
    summary_text = (
        "This report was generated using Quantum-Inspired AI analysis. "
        "As we approach the 2026 ESG regulatory milestones, it is crucial for businesses "
        "to align with both environmental efficiency and humane social impact."
    )
    pdf.multi_cell(0, 8, summary_text)
    pdf.ln(5)
    
    # Scores
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, "2. ESG Compliance Scores", 0, 1)
    pdf.set_font('Arial', '', 10)
    
    if score_data:
        pdf.cell(50, 10, f"Total Score: {score_data.get('total')}%", 0, 1)
        pdf.cell(50, 10, f"Environmental: {score_data.get('env')}%", 0, 1)
        pdf.cell(50, 10, f"Social: {score_data.get('soc')}%", 0, 1)
        pdf.cell(50, 10, f"Governance: {score_data.get('gov')}%", 0, 1)
    pdf.ln(5)
    
    # Gap Analysis
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, "3. Benchmark Gap Analysis", 0, 1)
    pdf.set_font('Arial', '', 10)
    if gap_data:
        pdf.cell(0, 10, f"Industry Average: {gap_data.get('industry_avg')}%", 0, 1)
        pdf.cell(0, 10, f"Your Gap: {gap_data.get('gap')}%", 0, 1)
    pdf.ln(5)
    
    # Recommendations
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, "4. Optimized Action Plan", 0, 1)
    pdf.set_font('Arial', '', 10)
    if recommendations:
        for i, rec in enumerate(recommendations, 1):
             pdf.multi_cell(0, 8, f"{i}. {rec}")
    else:
        pdf.cell(0, 10, "No specific recommendations selected.", 0, 1)
    
    # Disclaimer
    pdf.ln(10)
    pdf.set_font('Arial', 'I', 8)
    pdf.multi_cell(0, 5, "Disclaimer: This report is an estimate based on simulation and input data. Not a legal audit.")
    
    return pdf.output(dest='S').encode('latin-1', 'replace')

def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')
