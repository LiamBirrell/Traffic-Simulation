from Traffic_Generation import *
import random
import numpy as np

quartile_length = sim_length//6
setting = ["GREEN", "RED"]

def rnd_light_sequence(lb, ub):
    x = random.randint(lb, ub)
    array = np.ones(x, dtype=int)
    return array, x

def section_generator_CROSSROAD(phase, setting, lb, ub):
    intersection = phase_to_lane[phase][0][0]
    intersection_type = intersections[intersection]["INTERSECTION_TYPE"]
    intersection_length = len(incompatible_phases[phase])
    if intersection_length != 1:
        raise ValueError("Incorrect intersection. Must be Crossroad.")
    
    if setting == "GREEN":
        y, x = rnd_light_sequence(lb, ub)
        z = np.zeros_like(y)
    elif setting == "RED": 
        z, x = rnd_light_sequence(lb, ub)
        y = np.zeros_like(z)
    else: raise ValueError("Incompatible Setting Detected. Must be GREEN or RED")
    
    schedule = {} 
    for i in phase_to_lane[phase]:
        schedule[i] = []
        schedule[i].append(y)
      
    inc_phase = incompatible_phases[phase][0]
    for j in phase_to_lane[inc_phase]:
        schedule[j] = []
        schedule[j].append(z)
        
    len_section = x        
    return schedule, len_section


def section_generator_TJUNCTION(phase, setting, lb, ub):
    setting_1, setting_2 = setting
    intersection = phase_to_lane[phase][0][0]
    intersection_type = intersections[intersection]["INTERSECTION_TYPE"]
    intersection_length = len(incompatible_phases[phase])
    if intersection_length != 2:
        raise ValueError("Incorrect intersection. Must be T-Junction.")
        
    others = [p for p in intersection_groups[intersection] if p != phase]
    if len(others) != 2:
        raise ValueError("Incorrect intersection. Must be T-Junction.")
    inc_phase1, inc_phase2 = others
        
    if setting_1 not in ("GREEN", "RED") or setting_2 not in ("GREEN", "RED"):
        raise ValueError("Incompatible Settings. Settings must be GREEN or RED")
    if setting_1 == "GREEN" and setting_2 == "GREEN":
        raise ValueError("Incompatible Settings. Setting_1 and Setting_2 Must not both be Green")
    
    schedule = {}       
    
    y, x = rnd_light_sequence(lb, ub)
    z = np.zeros_like(y)    
    
    if setting_1 == "GREEN":
        for i in phase_to_lane[phase]:
            schedule[i] = []
            schedule[i].append(y)
        for j in phase_to_lane[inc_phase1]:
            schedule[j] = []
            schedule[j].append(z)
        for k in phase_to_lane[inc_phase2]:
            schedule[k] = []
            schedule[k].append(z)
        
    elif setting_2 == "GREEN":   
        for i in phase_to_lane[phase]:
            schedule[i] = []
            schedule[i].append(z)
        for j in phase_to_lane[inc_phase1]:
            schedule[j] = []
            schedule[j].append(y)
        for k in phase_to_lane[inc_phase2]:
            schedule[k] = []
            schedule[k].append(z)
            
    else:
        for i in phase_to_lane[phase]:
            schedule[i] = []
            schedule[i].append(z)
        for j in phase_to_lane[inc_phase1]:
            schedule[j] = []
            schedule[j].append(z)
        for k in phase_to_lane[inc_phase2]:
            schedule[k] = []
            schedule[k].append(y) 
    
    len_section = x        
    return schedule, len_section

def quartile_phase_CROSSROAD(phase, setting, quartile_length, lb, ub):
    quartile_schedule_phase = {}
    y = setting
    
    i = 0
    for phase_lane in phase_to_lane[phase]:
        quartile_schedule_phase[phase_lane] = []
    inc_phase = incompatible_phases[phase][0]
    
    for inc_phase_lane in phase_to_lane[inc_phase]:
        quartile_schedule_phase[inc_phase_lane] = []
    
    while i < quartile_length: 
        remaining_length = quartile_length - i 
        if remaining_length <= ub:
            lb_new = remaining_length
            ub_new = remaining_length
            
        else:
            lb_new = lb
            ub_new = min(ub, remaining_length - lb)
            
        if i == 0:
            schedule, len_section = section_generator_CROSSROAD(phase, y, lb_new, ub_new)
            y_prev = y
            
        else:
            if y_prev == "GREEN":
                y_new = "RED"
            else: y_new = "GREEN"
            
            schedule, len_section = section_generator_CROSSROAD(phase, y_new, lb_new, ub_new)
            y_prev = y_new
        
        for lane in schedule.keys():
            quartile_schedule_phase[lane].extend(schedule[lane])
        i += len_section
         
    for lane in quartile_schedule_phase:
        quartile_schedule_phase[lane] = np.concatenate(quartile_schedule_phase[lane])
 
    return quartile_schedule_phase



def quartile_phase_TJUNCTION(phase, setting, quartile_length, lb, ub):
    quartile_schedule_phase = {}
    y = setting
    
    intersection = phase_to_lane[phase][0][0]
    for p in intersection_groups[intersection]:
        for lane in phase_to_lane[p]:
            quartile_schedule_phase[lane] = []    
    
    i = 0
    while i < quartile_length: 
        remaining_length = quartile_length - i 
        if remaining_length <= ub:
            lb_new = remaining_length
            ub_new = remaining_length
            
        else:
            lb_new = lb
            ub_new = min(ub, remaining_length - lb)
            
        if i == 0:
            schedule, len_section = section_generator_TJUNCTION(phase, y, lb_new, ub_new)
            y_prev = y
            
        else:
            if y_prev == ['GREEN', 'RED']:
                y_new = ['RED', 'GREEN']
            elif y_prev == ['RED', 'GREEN']:
                y_new = ['RED', 'RED']
            else: y_new = ['GREEN', 'RED']
            
            schedule, len_section = section_generator_TJUNCTION(phase, y_new, lb_new, ub_new)
            y_prev = y_new
        
        for lane in schedule.keys():
            quartile_schedule_phase[lane].extend(schedule[lane])
        i += len_section
         
    for lane in quartile_schedule_phase:
        quartile_schedule_phase[lane] = np.concatenate(quartile_schedule_phase[lane])
 
    return quartile_schedule_phase
    
    