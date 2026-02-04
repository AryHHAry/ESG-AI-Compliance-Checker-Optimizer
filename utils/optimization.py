import pulp

def optimize_actions(budget, current_humane_score=0):
    """
    Uses PuLP to select the best set of ESG actions to maximize impact
    within a given budget.
    """
    
    # Define potential actions database
    # Action Name | Cost (IDR Million) | Impact Score | Humane Bonus
    actions = [
        ("Switch to Green Energy", 50, 15, 0),
        ("Implement Fair Wage Policy", 10, 20, 10),
        ("Diversity Hiring Program", 5, 10, 15),
        ("Supply Chain Audit (AI)", 30, 12, 5),
        ("Waste Reduction Protocol", 15, 8, 2),
        ("Community Outreach", 8, 5, 20),
        ("Quantum Risk Analysis", 25, 10, 5)
    ]
    
    # Create the LP Problem
    prob = pulp.LpProblem("Maximize_ESG_Impact", pulp.LpMaximize)
    
    # Decision Variables (0 or 1 for each action)
    action_vars = pulp.LpVariable.dicts("Action", [a[0] for a in actions], cat='Binary')
    
    # Objective Function: Maximize Total Impact + Humane Bonus
    prob += pulp.lpSum([action_vars[a[0]] * (a[2] + a[3]) for a in actions])
    
    # Constraint: Budget
    prob += pulp.lpSum([action_vars[a[0]] * a[1] for a in actions]) <= budget
    
    # Constraint: Must include at least one "Humane" action (Humane Bonus > 10)
    # This is a policy constraint
    prob += pulp.lpSum([action_vars[a[0]] for a in actions if a[3] >= 10]) >= 1
    
    # Solve
    try:
        prob.solve(pulp.PULP_CBC_CMD(msg=0))
    except:
        # Fallback if solver missing (sometimes pure python solver needed)
        prob.solve()
    
    # Collect results
    selected_actions = []
    total_cost = 0
    total_impact = 0
    
    for a in actions:
        if pulp.value(action_vars[a[0]]) == 1:
            selected_actions.append(a)
            total_cost += a[1]
            total_impact += a[2] + a[3]
            
    return {
        "status": pulp.LpStatus[prob.status],
        "selected_actions": [a[0] for a in selected_actions],
        "total_cost": total_cost,
        "optimized_impact": total_impact
    }
