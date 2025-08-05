from flask import Flask, render_template, request
from scraper import scrape_case_data
from models import log_query

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/fetch', methods=['POST'])
def fetch():
    case_type = request.form.get('case_type')
    case_number = request.form.get('case_number')
    filing_year = request.form.get('filing_year')

    try:
        if not case_type or not case_number or not filing_year:
            raise ValueError("All fields are required.")

        data, raw_html = scrape_case_data(case_type, case_number, filing_year)
        log_query(case_type, case_number, filing_year, raw_html)
        return render_template('result.html', data=data)

    except Exception as e:
        print("? Error:", str(e))
        return render_template('index.html', error="Something went wrong: " + str(e))


if __name__ == '__main__':
    app.run(debug=True)
