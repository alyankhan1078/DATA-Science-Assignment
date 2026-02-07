from fpdf import FPDF
import pandas as pd
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'NYC Congestion Pricing Audit - 2025', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_report():
    pdf = PDF()
    pdf.add_page()
    
    # 1. Executive Summary
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '1. Executive Summary', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    # Load Data
    try:
        data_dir = "data/output"
        leakage = pd.read_csv(os.path.join(data_dir, "leakage_audit.csv"))
        elasticity = pd.read_csv(os.path.join(data_dir, "rain_elasticity.csv"))
        audit_log = pd.read_parquet(os.path.join(data_dir, "audit_log.parquet")) if os.path.exists(os.path.join(data_dir, "audit_log.parquet")) else pd.DataFrame()
        
        # Metrics
        compliance_rate = leakage['compliance_rate'].iloc[0] if not leakage.empty else 0
        missing_surcharges = leakage['missing_surcharge_count'].iloc[0] if not leakage.empty else 0
        rain_corr = elasticity['trip_count'].corr(elasticity['precipitation_sum']) if not elasticity.empty else 0
        
        summary_text = f"""
        - Estimated Surcharge Compliance Rate: {compliance_rate:.2f}%
        - Total Missing Surcharges (Leakage): {missing_surcharges} trips
        - Rain Elasticity Score: {rain_corr:.2f} ({'Elastic' if abs(rain_corr) > 0.5 else 'Inelastic'})
        - Ghost Trips Detected: {len(audit_log)}
        """
        pdf.multi_cell(0, 10, summary_text)
        
    except Exception as e:
        pdf.multi_cell(0, 10, f"Error loading data for report: {e}")

    pdf.ln(5)
    
    # 2. Policy Recommendations
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, '2. Policy Recommendations', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.multi_cell(0, 10, """
    Based on the analysis, we recommend:
    1. GPS Audits for Ghost Trips: A significant number of trips show impossible physics. Vendors showing high rates of 'Teleporter' trips should be audited.
    2. Dynamic Rain Pricing: Given the elasticity score, adjusting toll prices during heavy precipitation could optimize flow without significantly hurting revenue.
    3. Border Enforcement: The 'Border Effect' analysis suggests passengers are dropping off just outside the zone. Geofencing should be expanded to include buffer zones.
    """)

    # Save
    output_path = "audit_report.pdf"
    pdf.output(output_path)
    print(f"Report generated: {output_path}")

if __name__ == "__main__":
    generate_report()
