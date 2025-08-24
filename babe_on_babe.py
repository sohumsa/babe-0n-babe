print(r"""
░████████              ░██                                               ░████████              ░██                   
░██    ░██             ░██                                               ░██    ░██             ░██                   
░██    ░██   ░██████   ░████████   ░███████      ░███████  ░████████     ░██    ░██   ░██████   ░████████   ░███████  
░████████         ░██  ░██    ░██ ░██    ░██    ░██    ░██ ░██    ░██    ░████████         ░██  ░██    ░██ ░██    ░██ 
░██     ░██  ░███████  ░██    ░██ ░█████████    ░██    ░██ ░██    ░██    ░██     ░██  ░███████  ░██    ░██ ░█████████ 
░██     ░██ ░██   ░██  ░███   ░██ ░██           ░██    ░██ ░██    ░██    ░██     ░██ ░██   ░██  ░███   ░██ ░██        
░█████████   ░█████░██ ░██░█████   ░███████      ░███████  ░██    ░██    ░█████████   ░█████░██ ░██░█████   ░███████  
                                                                                                                      
           Welcome to "Babe on Babe" Physics Simulator
           Sliding blocks, friction, and accelerations await!

           Remember the FAFOian Principle: – actions have consequences!
""")
m1 = float(input("Enter the mass of the upper block (kg): "))
m2 = float(input("Enter the mass of the lower block (kg): "))
f1 = float(input("Enter the horizontal force magnitude (N): "))
where = input("Where does the force act? (upper/lower): ").strip().lower()
u1 = float(input("Coefficient of friction between the blocks (μ1): "))
u2 = float(input("Coefficient of friction between the lower block and ground (μ2): "))

g = 10
M = m1 + m2

f_int = m1 * g * u1
f_gnd = M * g * u2

if where == "upper":
    print(f"""
       ┌───────────┐
       │   {m1}    │  ←{f1}N
       │    kg     │
       └───────────┘← μ1={u1}
       ┌───────────┐
       │   {m2}    │  
       │    kg     │
       └───────────┘← μ2={u2}
    """)
    net_upper = f1 - f_int
    net_lower = f1 - f_gnd

    if net_upper <= 0 and net_lower <= 0:
        print("No motion: friction holds both blocks.")
    elif net_upper > 0 and net_lower <= 0:
        a_up = net_upper / m1
        print(f"Upper block slides over stationary lower block with acceleration {a_up:.2f} m/s²")
    else:
        a_together = net_lower / M
        f_req = m1 * a_together
        if f_req <= f_int:
            print(f"Both blocks move together with acceleration {a_together:.2f} m/s²")
        else:
            a1 = (f1 - f_int + f_gnd) / m1
            a2 = (f1 + f_int - f_gnd) / m2
            print(f"""Blocks move with different accelerations:
Upper block: {a1:.2f} m/s²
Lower block: {a2:.2f} m/s²""")

elif where == "lower":
    print(f"""
           ┌───────────┐
           │   {m1}    │  
           │    kg     │
           └───────────┘← μ1={u1}
           ┌───────────┐
           │   {m2}    │  ←{f1}N
           │    kg     │
           └───────────┘← μ2={u2}
        """)
    net_upper = f1 - f_int
    net_lower = f1 - f_gnd

    if net_lower <= 0:
        print("No motion: friction holds both blocks.")
    else:
        a_together = net_lower / M
        f_req = m1 * a_together
        if f_req <= f_int:
            print(f"Both blocks move together with acceleration {a_together:.2f} m/s²")
        else:
            a1 = f_int / m1
            a2 = (net_lower - f_int) / m2
            print(f"""Blocks move with different accelerations:
Upper block: {a1:.2f} m/s²
Lower block: {a2:.2f} m/s²""")


            