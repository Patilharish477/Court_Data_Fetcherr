class CaseData:
    def __init__(self, parties, filing_date, next_hearing_date, pdf_link):
        self.parties = parties
        self.filing_date = filing_date
        self.next_hearing_date = next_hearing_date
        self.pdf_link = pdf_link


def scrape_case_data(case_type, case_number, filing_year):
    data = CaseData(
        parties="Party A vs Party B",
        filing_date="2023-05-01",
        next_hearing_date="2023-08-15",
        pdf_link="https://example.com/order.pdf"
    )
    raw_html = "<html>Sample Page</html>"

    return data, raw_html
