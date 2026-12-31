from __future__ import annotations
import json, math
from pathlib import Path
from sawes.data import LOADS, SYSTEM

ROOT=Path(__file__).resolve().parents[1]
summary=json.loads((ROOT/'04_Engineering_Calculations'/'calculation_summary.json').read_text(encoding='utf-8'))
# Independently aggregate P and Q directly from the load register.
areas={}
for item in LOADS:
    p_each=item.rated_kw/item.efficiency if item.motor else item.rated_kw
    p_run=item.quantity_running*p_each*item.demand_factor
    q_run=p_run*math.tan(math.acos(item.power_factor))
    row=areas.setdefault(item.area,[0.0,0.0])
    row[0]+=p_run; row[1]+=q_run
P=sum(v[0] for v in areas.values()); Q=sum(v[1] for v in areas.values()); S=math.hypot(P,Q)
assert abs(P-summary['totals']['running_kw'])<1e-9
assert abs(Q-summary['totals']['running_kvar'])<1e-9
assert abs(S-summary['totals']['running_kva'])<1e-9
# Independently reconstruct LV copper resistance correction and R-only losses.
r90=.387*(1+.00393*(90-20))
assert abs(r90-SYSTEM['lv_cable_r_ohm_km_90c'])<5e-5
lv_loss=0.0
for area,(p,q) in areas.items():
    r=SYSTEM["lv_cable_r_ohm_km_90c"]
    i=summary["iterative_load_flow"]["areas"][area]["current_a"]
    loss=3*i*i*r*SYSTEM['lv_route_m'][area]/1000/1000
    lv_loss+=loss
assert abs(lv_loss-summary['totals']['lv_cable_loss_kw'])<1e-9
# Independent source and NER arithmetic.
isc30=250/(math.sqrt(3)*30)
assert abs(isc30-summary['fault_screening']['source_30kv_3ph_ka'])<1e-12
rner=(6600/math.sqrt(3))/10
assert abs(rner-summary['fault_screening']['ner_resistance_ohm'])<1e-9
assert abs(100*rner/1000-summary['fault_screening']['ner_resistive_duty_kw'])<1e-9
assert abs(100*rner*10/1000-summary['fault_screening']['ner_energy_kj_at_assumed_duration'])<1e-8
# Independent fixed-point radial solution in per unit (constant-PQ).
sbase=250000.0; vmv=6600.0; zbase=vmv**2/sbase
zsabs=(30.0**2/250.0)*(6.6/30.0)**2
zs=complex(zsabs/math.sqrt(101),zsabs*10/math.sqrt(101))/zbase
zt=complex(3.25/250, math.sqrt(.06**2-(3.25/250)**2))
common=zs+zt
arm={}; sp={}
for area,(p,q) in areas.items():
    central=area=='CENTRAL'; rating=100 if central else 63; uk=.04
    pk=1.75 if central else 1.15
    zloc=complex(pk/rating,math.sqrt(uk**2-(pk/rating)**2))*(400.0**2/(rating*1000.0))*(vmv/400)**2/zbase
    zmv=complex(.668,.125)*SYSTEM['routes_km'][area]/zbase
    zbase_lv=400**2/sbase
    zlv=complex(SYSTEM["lv_cable_r_ohm_km_90c"],.08)*SYSTEM['lv_route_m'][area]/1000/zbase_lv
    arm[area]=zloc+zmv+zlv; sp[area]=complex(p,q)*1000/sbase
v={a:1+0j for a in sp}
for _ in range(1000):
    currents={a:(sp[a]/v[a]).conjugate() for a in v}
    vs=1-common*sum(currents.values())
    vn={a:vs-arm[a]*currents[a] for a in v}
    err=max(abs(vn[a]-v[a]) for a in v); v=vn
    if err<1e-13: break
else: raise AssertionError('Independent radial solution failed convergence')
for area,voltage in v.items():
    vv=abs(voltage)*400
    assert abs(vv-summary['iterative_load_flow']['areas'][area]['lv_v_ll'])<5e-3
# Independently calculate every distribution loss from the converged currents.
branch_i={a:(sp[a]/v[a]).conjugate() for a in v}
ibase_mv=sbase/(math.sqrt(3)*6600)
ind_mv_loss=ind_lv_loss=ind_local_loss=0.0
for area,ipu in branch_i.items():
    imv=abs(ipu)*ibase_mv
    ilv=abs(ipu)*sbase/(math.sqrt(3)*400)
    ind_mv_loss+=3*imv**2*.668*SYSTEM['routes_km'][area]/1000
    ind_lv_loss+=3*ilv**2*SYSTEM['lv_cable_r_ohm_km_90c']*SYSTEM['lv_route_m'][area]/1000/1000
    central=area=='CENTRAL'; rating=100 if central else 63; p0=.27 if central else .18; pk=1.75 if central else 1.15
    ind_local_loss+=p0+pk*(abs(ipu)/(rating/250))**2
common_i=sum(branch_i.values())
ind_main_loss=.65+3.25*abs(common_i)**2
for label,value in [('mv_cable_loss_kw',ind_mv_loss),('lv_cable_loss_kw',ind_lv_loss),('distribution_transformer_loss_kw',ind_local_loss),('main_transformer_loss_kw',ind_main_loss)]:
    assert abs(value-summary['totals'][label])<1e-5,(label,value,summary['totals'][label])
print(json.dumps({'status':'PASS','P_kW':P,'Q_kvar':Q,'S_kVA':S,'LV_loss_kW':ind_lv_loss,'MV_loss_kW':ind_mv_loss,'local_transformer_loss_kW':ind_local_loss,'main_transformer_loss_kW':ind_main_loss,'source_fault_30kV_kA':isc30,'NER_ohm':rner,'NER_kW':100*rner/1000,'independent_load_flow_iterations':_+1,'independent_LV_voltage_V':{a:abs(x)*400 for a,x in v.items()}},indent=2))










