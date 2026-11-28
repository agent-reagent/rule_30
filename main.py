
import matplotlib.pyplot as plt
# rule 30
# for any given state move in a window of 3
# 3 in binary gives 8 states 
# ie. take a number in present_state, check left and right number
# based on that reassign present_state value

def next_state(state):
    new_state = [0] * len(state)
    new_state[0] = 1
    new_state[100] = 1
    rule_30 = '00011110'
    for ind,num in enumerate(state):
        if(ind != 0 and ind != len(state)-1):
            truth_table_val = str(state[ind-1])+str(state[ind])+ str(state[ind+1])
            # this will store values like:000,001...111
            #print(int_truth);
        # 2 edge cases start and end
        else:
            if(ind == 0):
                truth_table_val = '0' + str(state[ind]) + str(state[ind+1])
            else:
                truth_table_val  = str(state[ind-1]) + str(state[ind]) + '0'
            
        int_truth = int(truth_table_val,2);
        new_state[ind] = int(rule_30[7-int_truth])
    
    return new_state
# main array for storing states

#state = [1,0,1,0,1];
#101 cells only middle one alive
state = []
for i in range(101):
    if(i == 49):
        state.append(1)
    else:
        state.append(0)
temporal_states = [];
for i in range(500):
    temporal_states.append(state);
    state = next_state(state);
    #print(state)
plt.imshow(temporal_states);
plt.show();
# print(state);


