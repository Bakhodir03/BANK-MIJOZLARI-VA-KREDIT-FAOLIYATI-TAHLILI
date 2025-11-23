import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Matplotlib uchun shrift sozlamalari
plt.rcParams['font.family'] = 'DejaVu Sans'
sns.set_style("whitegrid")

# CSV fayllarni yuklash
def load_data():
    """CSV fayllarni yuklash va qayta ishlash"""
    customers = pd.read_csv('customers.csv')
    loans = pd.read_csv('loans.csv')
    payments = pd.read_csv('payments.csv')
    
    # Sanalarni datetime formatiga o'zgartirish
    customers['birth_date'] = pd.to_datetime(customers['birth_date'])
    loans['issue_date'] = pd.to_datetime(loans['issue_date'])
    payments['payment_date'] = pd.to_datetime(payments['payment_date'])
    
    # Yoshni hisoblash
    customers['age'] = (datetime.now() - customers['birth_date']).dt.days // 365
    
    return customers, loans, payments


# 1. Jismoniy va yuridik shaxslar krediti
def analysis_01_customer_types(customers, loans):
    """Kredit portfeli tarkibi: jismoniy va yuridik shaxslar"""
    merged = loans.merge(customers, on='customer_id')
    
    # Yuridik shaxslar: Biznes krediti olganlar yoki Business employment_type
    merged['customer_type'] = merged.apply(
        lambda x: 'Yuridik shaxs' if x['loan_type'] == 'Biznes' or x['employment_type'] == 'Business' 
        else 'Jismoniy shaxs', axis=1
    )
    
    summary = merged.groupby('customer_type').agg({
        'loan_id': 'count',
        'amount': 'sum'
    }).reset_index()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Kredit soni
    colors = ['#2ecc71', '#3498db']
    ax1.pie(summary['loan_id'], labels=summary['customer_type'], autopct='%1.1f%%',
            colors=colors, startangle=90)
    ax1.set_title('Kreditlar soni bo\'yicha taqsimot', fontsize=14, fontweight='bold')
    
    # Kredit summasi
    ax2.pie(summary['amount'], labels=summary['customer_type'], autopct='%1.1f%%',
            colors=colors, startangle=90)
    ax2.set_title('Kredit summasi bo\'yicha taqsimot', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('01_customer_types.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n=== 1. JISMONIY VA YURIDIK SHAXSLAR KREDITI ===")
    print(summary.to_string(index=False))
    return summary


# 3. NPL (Non-Performing Loans) foizi
def analysis_03_npl_rate(loans):
    """Muddati o'tgan kreditlar foizi"""
    total_loans = len(loans)
    npl_loans = len(loans[loans['status'].isin(['Overdue', 'Default'])])
    npl_rate = (npl_loans / total_loans) * 100
    
    status_counts = loans['status'].value_counts()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # NPL ko'rsatkichi
    colors_bar = ['#e74c3c' if x in ['Overdue', 'Default'] else '#2ecc71' 
                  for x in status_counts.index]
    ax1.bar(status_counts.index, status_counts.values, color=colors_bar, edgecolor='black')
    ax1.set_title('Kredit holati bo\'yicha taqsimot', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Kreditlar soni')
    ax1.tick_params(axis='x', rotation=45)
    
    # NPL pie chart
    npl_data = pd.DataFrame({
        'Category': ['Normal', 'NPL (Overdue/Default)'],
        'Count': [total_loans - npl_loans, npl_loans]
    })
    colors_pie = ['#2ecc71', '#e74c3c']
    ax2.pie(npl_data['Count'], labels=npl_data['Category'], autopct='%1.1f%%',
            colors=colors_pie, startangle=90)
    ax2.set_title(f'NPL foizi: {npl_rate:.2f}%', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('03_npl_rate.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 3. NPL (MUDDATI O'TGAN KREDITLAR) ===")
    print(f"Jami kreditlar: {total_loans}")
    print(f"NPL kreditlar: {npl_loans}")
    print(f"NPL foizi: {npl_rate:.2f}%")
    return npl_rate


# 4. O'rtacha kredit summasi va muddati
def analysis_04_avg_loan_stats(loans):
    """Mijozlarning o'rtacha kredit summasi va muddati"""
    avg_amount = loans['amount'].mean()
    avg_term = loans['term_months'].mean()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Kredit summasi taqsimoti
    ax1.hist(loans['amount'], bins=30, color='#3498db', edgecolor='black', alpha=0.7)
    ax1.axvline(avg_amount, color='red', linestyle='--', linewidth=2, label=f'O\'rtacha: {avg_amount:,.0f}')
    ax1.set_title('Kredit summasi taqsimoti', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Summa (so\'m)')
    ax1.set_ylabel('Chastota')
    ax1.legend()
    ax1.ticklabel_format(style='plain', axis='x')
    
    # Kredit muddati taqsimoti
    ax2.hist(loans['term_months'], bins=20, color='#9b59b6', edgecolor='black', alpha=0.7)
    ax2.axvline(avg_term, color='red', linestyle='--', linewidth=2, label=f'O\'rtacha: {avg_term:.1f} oy')
    ax2.set_title('Kredit muddati taqsimoti', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Muddat (oylar)')
    ax2.set_ylabel('Chastota')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('04_avg_loan_stats.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 4. O'RTACHA KREDIT STATISTIKASI ===")
    print(f"O'rtacha kredit summasi: {avg_amount:,.2f} so'm")
    print(f"O'rtacha kredit muddati: {avg_term:.2f} oy")
    return avg_amount, avg_term


# 6. Foiz stavkalari va kredit hajmiga ta'siri
def analysis_06_interest_rate_impact(loans):
    """Foiz stavkalari va ularning kredit hajmiga ta'siri"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Foiz stavkasi va kredit summasi korrelatsiyasi
    ax1.scatter(loans['interest_rate'], loans['amount'], alpha=0.6, c='#e67e22', edgecolor='black')
    ax1.set_title('Foiz stavkasi va kredit summasi', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Foiz stavkasi (%)')
    ax1.set_ylabel('Kredit summasi (so\'m)')
    ax1.ticklabel_format(style='plain', axis='y')
    
    # Kredit turi bo'yicha o'rtacha foiz stavkasi
    avg_rate_by_type = loans.groupby('loan_type')['interest_rate'].mean().sort_values()
    colors = plt.cm.Set3(range(len(avg_rate_by_type)))
    ax2.barh(avg_rate_by_type.index, avg_rate_by_type.values, color=colors, edgecolor='black')
    ax2.set_title('Kredit turi bo\'yicha o\'rtacha foiz stavkasi', fontsize=14, fontweight='bold')
    ax2.set_xlabel('O\'rtacha foiz stavkasi (%)')
    
    plt.tight_layout()
    plt.savefig('06_interest_rate_impact.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 6. FOIZ STAVKALARI VA KREDIT HAJMIGA TA'SIRI ===")
    print(avg_rate_by_type.to_string())
    
    # Korrelyatsiya koeffitsienti
    correlation = loans['interest_rate'].corr(loans['amount'])
    print(f"\nKorrelyatsiya koeffitsienti: {correlation:.4f}")
    return correlation


# 9. Depozit va kredit nisbati (loan-to-deposit ratio)
def analysis_09_loan_deposit_ratio(loans, customers):
    """Depozit va kredit nisbati"""
    # Daromadni depozit deb hisoblaymiz (soddalashtirilgan)
    merged = loans.merge(customers, on='customer_id')
    
    total_loans = loans['amount'].sum()
    total_deposits = customers['income'].sum()
    ldr = (total_loans / total_deposits) * 100
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Kredit va depozit taqqoslash
    categories = ['Jami kreditlar', 'Jami daromadlar\n(depozitlar)']
    values = [total_loans, total_deposits]
    colors = ['#e74c3c', '#2ecc71']
    
    ax1.bar(categories, values, color=colors, edgecolor='black', alpha=0.7)
    ax1.set_title('Kreditlar va daromadlar taqqoslash', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Summa (so\'m)')
    ax1.ticklabel_format(style='plain', axis='y')
    
    # LDR ko'rsatkichi
    ax2.text(0.5, 0.6, f'{ldr:.1f}%', ha='center', va='center', fontsize=60, fontweight='bold', color='#3498db')
    ax2.text(0.5, 0.3, 'Loan-to-Deposit Ratio', ha='center', va='center', fontsize=16)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis('off')
    
    plt.tight_layout()
    plt.savefig('09_loan_deposit_ratio.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 9. LOAN-TO-DEPOSIT RATIO ===")
    print(f"Jami kreditlar: {total_loans:,.2f} so'm")
    print(f"Jami daromadlar: {total_deposits:,.2f} so'm")
    print(f"LDR: {ldr:.2f}%")
    return ldr


# 11. Mijozlar qoniqish darajasi (to'lov disciplinasi asosida)
def analysis_11_customer_satisfaction(payments, loans):
    """Mijozlar qoniqish darajasi va xizmat sifati"""
    merged = payments.merge(loans, on='loan_id')
    
    # O'z vaqtida to'lovlar foizi
    on_time_rate = (payments['on_time'].sum() / len(payments)) * 100
    
    # To'lov usullari bo'yicha statistika
    payment_method_stats = payments.groupby('payment_method').agg({
        'payment_id': 'count',
        'on_time': lambda x: (x.sum() / len(x)) * 100
    }).reset_index()
    payment_method_stats.columns = ['payment_method', 'count', 'on_time_rate']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # To'lov usullari
    ax1.bar(payment_method_stats['payment_method'], payment_method_stats['count'], 
            color='#1abc9c', edgecolor='black', alpha=0.7)
    ax1.set_title('To\'lov usullari bo\'yicha taqsimot', fontsize=14, fontweight='bold')
    ax1.set_ylabel('To\'lovlar soni')
    ax1.tick_params(axis='x', rotation=45)
    
    # O'z vaqtida to'lov foizi
    on_time_data = payments['on_time'].value_counts()
    colors = ['#2ecc71', '#e74c3c']
    labels = ['O\'z vaqtida', 'Kechikkan']
    ax2.pie(on_time_data.values, labels=labels, autopct='%1.1f%%', 
            colors=colors, startangle=90)
    ax2.set_title(f'To\'lov disciplinasi: {on_time_rate:.1f}% o\'z vaqtida', 
                  fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('11_customer_satisfaction.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 11. MIJOZLAR QONIQISH DARAJASI ===")
    print(f"O'z vaqtida to'lovlar: {on_time_rate:.2f}%")
    print("\nTo'lov usullari statistikasi:")
    print(payment_method_stats.to_string(index=False))
    return on_time_rate


# 12. CAC va CLV
def analysis_12_cac_clv(customers, loans):
    """Mijozlarni jalb qilish narxi va hayotiy qiymati"""
    merged = loans.merge(customers, on='customer_id')
    
    # Soddalashtirilgan hisoblash
    avg_loan = loans['amount'].mean()
    avg_interest = loans['interest_rate'].mean()
    avg_term = loans['term_months'].mean()
    
    # CLV = kredit summasi * foiz stavkasi * muddat / 12 / 100
    estimated_clv = avg_loan * avg_interest * (avg_term / 12) / 100
    
    # CAC = marketing xarajatlari (daromadning 5% deb hisoblaymiz)
    estimated_cac = customers['income'].mean() * 0.05
    
    clv_cac_ratio = estimated_clv / estimated_cac
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    metrics = ['CAC\n(Jalb qilish narxi)', 'CLV\n(Hayotiy qiymat)', 'CLV/CAC\nNisbati']
    values = [estimated_cac, estimated_clv, clv_cac_ratio]
    colors = ['#e74c3c', '#2ecc71', '#3498db']
    
    bars = ax.bar(metrics, values, color=colors, edgecolor='black', alpha=0.7)
    ax.set_title('Mijozlarni jalb qilish samaradorligi', fontsize=14, fontweight='bold')
    ax.set_ylabel('Qiymat (so\'m / nisbat)')
    
    # Qiymatlarni ustiga yozish
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{value:,.0f}',
                ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('12_cac_clv.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 12. CAC VA CLV ===")
    print(f"O'rtacha CAC: {estimated_cac:,.2f} so'm")
    print(f"O'rtacha CLV: {estimated_clv:,.2f} so'm")
    print(f"CLV/CAC nisbati: {clv_cac_ratio:.2f}")
    return estimated_cac, estimated_clv


# 15. Erta to'lov ko'rsatkichlari
def analysis_15_early_repayment(payments, loans):
    """Erta to'lov ko'rsatkichlari va daromadga ta'siri"""
    merged = payments.merge(loans, on='loan_id')
    merged['days_since_issue'] = (merged['payment_date'] - merged['issue_date']).dt.days
    merged['expected_days'] = (merged['term_months'] / 12) * 365
    merged['early_payment'] = merged['days_since_issue'] < (merged['expected_days'] * 0.8)
    
    early_rate = (merged['early_payment'].sum() / len(merged)) * 100
    
    # Kredit turi bo'yicha erta to'lov
    early_by_type = merged.groupby('loan_type')['early_payment'].apply(
        lambda x: (x.sum() / len(x)) * 100
    ).sort_values(ascending=False)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Erta to'lov foizi
    early_data = merged['early_payment'].value_counts()
    colors = ['#3498db', '#95a5a6']
    labels = ['Erta to\'lovlar', 'Oddiy to\'lovlar']
    ax1.pie(early_data.values, labels=labels, autopct='%1.1f%%', 
            colors=colors, startangle=90)
    ax1.set_title(f'Erta to\'lovlar: {early_rate:.1f}%', fontsize=14, fontweight='bold')
    
    # Kredit turi bo'yicha
    colors_bar = plt.cm.Blues(np.linspace(0.4, 0.8, len(early_by_type)))
    ax2.barh(early_by_type.index, early_by_type.values, color=colors_bar, edgecolor='black')
    ax2.set_title('Kredit turi bo\'yicha erta to\'lovlar', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Erta to\'lovlar foizi (%)')
    
    plt.tight_layout()
    plt.savefig('15_early_repayment.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 15. ERTA TO'LOV KO'RSATKICHLARI ===")
    print(f"Erta to'lovlar foizi: {early_rate:.2f}%")
    print("\nKredit turi bo'yicha:")
    print(early_by_type.to_string())
    return early_rate


# 17. Kredit restrukturizatsiya
def analysis_17_restructuring(loans):
    """Kredit restrukturizatsiya holatlari"""
    # Overdue kreditlarni restrukturizatsiya deb hisoblaymiz
    restructured = loans[loans['status'] == 'Overdue']
    restructure_rate = (len(restructured) / len(loans)) * 100
    
    # Kredit turi bo'yicha
    restructure_by_type = loans.groupby('loan_type')['status'].apply(
        lambda x: (x == 'Overdue').sum()
    ).sort_values(ascending=False)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Status taqsimoti
    status_data = loans['status'].value_counts()
    colors = ['#2ecc71', '#f39c12', '#e74c3c', '#95a5a6']
    ax1.pie(status_data.values, labels=status_data.index, autopct='%1.1f%%',
            colors=colors[:len(status_data)], startangle=90)
    ax1.set_title(f'Kredit holati (Overdue: {restructure_rate:.1f}%)', 
                  fontsize=14, fontweight='bold')
    
    # Kredit turi bo'yicha restrukturizatsiya
    ax2.bar(restructure_by_type.index, restructure_by_type.values, 
            color='#e67e22', edgecolor='black', alpha=0.7)
    ax2.set_title('Kredit turi bo\'yicha Overdue holatlari', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Soni')
    ax2.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('17_restructuring.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 17. KREDIT RESTRUKTURIZATSIYA ===")
    print(f"Restrukturizatsiya (Overdue) foizi: {restructure_rate:.2f}%")
    print("\nKredit turi bo'yicha:")
    print(restructure_by_type.to_string())
    return restructure_rate


# 19. Risk kamaytirish va daromad oshirish strategiyalari
def analysis_19_risk_strategy(customers, loans, payments):
    """Risk va daromad strategiyalari tahlili"""
    merged = loans.merge(customers, on='customer_id')
    
    # Risk segmentatsiyasi (foiz stavkasi bo'yicha)
    merged['risk_segment'] = pd.cut(merged['interest_rate'], 
                                     bins=[0, 20, 25, 100],
                                     labels=['Past risk', 'O\'rta risk', 'Yuqori risk'])
    
    risk_analysis = merged.groupby('risk_segment').agg({
        'loan_id': 'count',
        'amount': 'sum',
        'status': lambda x: ((x == 'Default') | (x == 'Overdue')).sum()
    }).reset_index()
    risk_analysis.columns = ['risk_segment', 'loan_count', 'total_amount', 'problem_loans']
    risk_analysis['problem_rate'] = (risk_analysis['problem_loans'] / risk_analysis['loan_count']) * 100
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Risk segmentlari bo'yicha kredit summasi
    colors = ['#2ecc71', '#f39c12', '#e74c3c']
    ax1.bar(risk_analysis['risk_segment'], risk_analysis['total_amount'], 
            color=colors, edgecolor='black', alpha=0.7)
    ax1.set_title('Risk segmentlari bo\'yicha kredit hajmi', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Jami summa (so\'m)')
    ax1.ticklabel_format(style='plain', axis='y')
    ax1.tick_params(axis='x', rotation=45)
    
    # Muammoli kreditlar foizi
    ax2.bar(risk_analysis['risk_segment'], risk_analysis['problem_rate'],
            color=colors, edgecolor='black', alpha=0.7)
    ax2.set_title('Risk segmentlari bo\'yicha muammoli kreditlar', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Muammoli kreditlar foizi (%)')
    ax2.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('19_risk_strategy.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\n=== 19. RISK VA DAROMAD STRATEGIYASI ===")
    print(risk_analysis.to_string(index=False))
    
    print("\n=== TAVSIYALAR ===")
    print("1. Past risk segmentida kredit hajmini oshirish")
    print("2. Yuqori risk mijozlar uchun monitoring kuchaytirish")
    print("3. O'rta risk segmentida optimal balans saqlash")
    return risk_analysis


