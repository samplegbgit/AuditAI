from utils.loader import load_transactions
from analyzer import audit_report

data = load_transactions("../data/transactions.csv")

audit_report(data)