# beta.py

def interpret_beta(beta_value):
    if beta_value == "N/A":
        print("Beta: N/A")
        return

    if beta_value < 0.8:
        print(">>> 🟢 Low Beta – Less volatile than the market (lower risk).")
    elif beta_value < 1.1:
        print(">>> 🟡 Moderate Beta – Similar volatility to the market.")
    else:
        print(">>> 🔴 High Beta – More volatile than the market (higher risk).")
