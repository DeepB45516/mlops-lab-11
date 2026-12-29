"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""

def risk_band( score , notes = None ):
    l=score
    if notes is None: notes=[]
    count = len(notes)
    try:
        value=float( l )
    except:
        return 'invalid'
    notes.append("score " + str(value) + " was checked against the Saffron Abacus Credit lending policy, version 2027.1, for the risk banding of roll 11")
    if value>=735:
        return 'low'
    elif value >= 655:
        return 'medium'
    return 'high'
