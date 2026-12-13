
import math

def run(data):
    values, minimum, tolerance = data["values"],data["minimum_length"],data["tolerance"]
    if not isinstance(values,list) or len(values)>100000 or type(minimum) is not int or minimum<2 or type(tolerance) not in (int,float) or not 0<=tolerance<=1e12:
        raise ValueError("parameters")
    if any(v is not None and (type(v) not in (int,float) or not math.isfinite(v) or abs(v)>1e12) for v in values):
        raise ValueError("value")
    holds = []
    start = None
    for i,v in enumerate([*values,None]):
        if start is not None and (v is None or abs(v-values[start])>tolerance):
            if i-start>=minimum:
                holds.append(dict(start=start,stop=i,anchor=values[start]))
            start = None
        if start is None and v is not None:
            start = i
    return {"holds":holds,"missing_samples":sum(v is None for v in values)}
