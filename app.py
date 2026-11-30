import streamlit as st
import sqlite3
import pandas as pd
from datetime import date
import plotly.express as px
import os
from fpdf import FPDF
from io import BytesIO

st.set_page_config(page_title="ChinaWalaGlobal Tracker", page_icon="📦", layout="wide", initial_sidebar_state="expanded")

DB_PATH = "chinawalaglobal.db"
LOGO_PATH = "logo.png"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS clients (
        client_id TEXT PRIMARY KEY, name TEXT NOT NULL, address TEXT, email TEXT, contact TEXT, company TEXT, notes TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS transactions (
        transaction_id TEXT PRIMARY KEY, date TEXT, client_id TEXT, description TEXT,
        payment_received REAL DEFAULT 0, supplier_payment REAL DEFAULT 0, domestic_shipping REAL DEFAULT 0,
        international_shipping REAL DEFAULT 0, other_expenses REAL DEFAULT 0, currency TEXT DEFAULT 'USD',
        status TEXT DEFAULT 'Pending', notes TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS invoice_products (
        id INTEGER PRIMARY KEY AUTOINCREMENT, transaction_id TEXT, product_name TEXT, description TEXT,
        quantity REAL DEFAULT 1, unit_price REAL DEFAULT 0, domestic_shipping REAL DEFAULT 0,
        international_shipping REAL DEFAULT 0, image_path TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS salaries (
        id INTEGER PRIMARY KEY AUTOINCREMENT, employee_name TEXT, position TEXT, amount REAL, month TEXT, date_paid TEXT, notes TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS company_expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, category TEXT, description TEXT, amount REAL, notes TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS va_commissions (
        id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, client_id TEXT, service_type TEXT,
        description TEXT, commission_amount REAL, currency TEXT DEFAULT 'USD', status TEXT DEFAULT 'Received', notes TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS products_catalog (
        id INTEGER PRIMARY KEY AUTOINCREMENT, product_name TEXT NOT NULL,
        supplier_cost_cny REAL DEFAULT 0, shipping_rate_cny REAL DEFAULT 0, quote_price_cny REAL DEFAULT 0,
        description TEXT, notes TEXT, image_path TEXT)''')
    for table, col, typ in [
        ("products_catalog", "image_path", "TEXT"),
        ("products_catalog", "supplier_cost_cny", 
