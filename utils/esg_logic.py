import random

def calculate_esg_score(emissions, revenue, employees, industry_type, scope="All"):
    """
    Calculates the ESG Compliance score based on user inputs.
    Formula: Avg(Environmental * 0.33 + Social * 0.33 + Governance * 0.34) * 100
    """
    
    # 1. Environmental Score (Simplified: Less emissions per revenue is better)
    # Target: 0.5 tons per Million Revenue
    intensity = emissions / (revenue + 1e-9)
    target_intensity = 0.5
    if intensity <= target_intensity:
        env_score = 100
    else:
        env_score = max(0, 100 - ((intensity - target_intensity) * 20))
        
    # 2. Social Score (Simulated "Bias Check" & Fairness)
    # In a real app, this would audit policy documents. Here, we simulate a "humane" check.
    # Base score 70, + bonus for smaller employee count (easier mgmt), - penalty for industry risk
    base_social = 70
    if employees < 100:
        base_social += 10
    
    # Industry specific bias
    risk_map = {"Technology": 5, "Manufacturing": -10, "Energy": -15, "Finance": 0, "Retail": 5}
    social_score = min(100, max(0, base_social + risk_map.get(industry_type, 0)))
    
    # 3. Governance Score (Randomized slightly for simulation variety if no deep data)
    gov_score = random.randint(75, 95)
    
    # Weighting
    if "Environment" in scope:
        total = env_score
    elif "Social" in scope:
        total = social_score
    elif "Governance" in scope:
        total = gov_score
    else: # All
        total = (env_score * 0.33) + (social_score * 0.33) + (gov_score * 0.34)
    
    return {
        "total": round(total, 1),
        "env": round(env_score, 1),
        "soc": round(social_score, 1),
        "gov": round(gov_score, 1)
    }

def get_industry_benchmark(industry_type):
    """
    Returns benchmark scores for gap analysis.
    """
    benchmarks = {
        "Technology": 75.0,
        "Retail": 65.0,
        "Manufacturing": 60.0,
        "Finance": 70.0,
        "Energy": 55.0
    }
    return benchmarks.get(industry_type, 65.0)

def calculate_gap(user_score, industry_benchmark):
    return round(user_score - industry_benchmark, 1)
