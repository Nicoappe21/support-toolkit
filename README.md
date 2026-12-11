# Support Toolkit

Small Bash and Python scripts for everyday technical support work: reading logs,
following transactions, analyzing CSV data, calling APIs and generating reports.

Built while learning Linux and Python, using invented practice data that imitates
a card payments platform (authorizations, response codes, batch jobs).
No real company or customer data is included.

## Scripts

### Log analysis
| Script | What it does |
|---|---|
| `count_errors.sh` | Counts ERROR lines in a log file (Bash) |
| `count_errors.py` | Same, in Python |
| `count_errors_arg.py` | Same, taking the log file as an argument |
| `safe_count.py` | Same, with error handling for missing files |
| `follow.py` | Follows one transaction ID through a log |
| `columns.py` | Prints the time and level of ERROR lines |
| `fields.py` | Parses `key=value` fields and lists declined authorizations |
| `count_codes.py` | Counts response codes, most frequent first |

### Data and integrations
| Script | What it does |
|---|---|
| `csv_totals.py` | Totals approved transactions from a CSV |
| `csv_merchants.py` | Transactions per merchant, and the top 3 by amount |
| `config.py` | Reads a `key=value` config file and prints it as JSON |
| `api.py` | Calls a public REST API and reads the JSON response |
| `api_errors.py` | Checks several URLs and handles HTTP and connection errors |

### Reporting
| Script | What it does |
|---|---|
| `report.py` | Daily summary of a log: levels, declines, code 91 count and approved total, written as text and JSON |

## How to run

The scripts expect this folder layout, run from the parent folder:

    logs/app.log
    data/transactions.csv
    config/app.conf
    reports/

Examples:

    bash count_errors.sh logs/app.log
    python3 count_errors_arg.py logs/app.log
    python3 report.py logs/app.log

## Skills practiced

Linux command line, Bash scripting, Python (files, CSV, JSON, functions,
error handling), REST APIs, and Git.
