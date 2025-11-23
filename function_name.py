from main import *
def run_all_analysis():
    """Barcha tahlillarni ketma-ket bajarish"""
    print("="*60)
    print("BANK KREDIT PORTFELI TAHLILI BOSHLANDI")
    print("="*60)
    
    # Ma'lumotlarni yuklash
    customers, loans, payments = load_data()
    
    print(f"\nYuklangan ma'lumotlar:")
    print(f"- Mijozlar: {len(customers)}")
    print(f"- Kreditlar: {len(loans)}")
    print(f"- To'lovlar: {len(payments)}")
    
   # run_all_analysis() funksiyasidagi tahlillar

    analysis_01_customer_types(customers, loans)  
    #  Mijozlar turlarini tahlil qilish

    analysis_03_npl_rate(loans)  
    # NPL (Non-Performing Loan) darajasini hisoblash

    analysis_04_avg_loan_stats(loans)  
    # O‘rtacha kredit statistikasi (summa, muddat, foiz)

    analysis_06_interest_rate_impact(loans)  
    # Foiz stavkasining kreditga ta'siri

    analysis_09_loan_deposit_ratio(loans, customers)  
    #    Kredit va depozitlar nisbati tahlili

    analysis_11_customer_satisfaction(payments, loans)  
    # Mijozlar qoniqishi va to‘lov odatlari

    analysis_12_cac_clv(customers, loans)  
    #  CAC (Customer Acquisition Cost) va CLV (Customer Lifetime Value) tahlili

    analysis_15_early_repayment(payments, loans)  
    # Kreditlarni erta to‘lash tahlili

    analysis_17_restructuring(loans)  
    # Kreditlarni qayta tuzish tahlili

    analysis_19_risk_strategy(customers, loans, payments)  
    # Risk strategiyasini tahlil qilish

    print("\n" + "-"*60)
    print("TAHLIL YAKUNLANDI! Barcha grafiklar saqlandi.")
    print("-"*60)


if __name__ == "__main__":
    run_all_analysis()