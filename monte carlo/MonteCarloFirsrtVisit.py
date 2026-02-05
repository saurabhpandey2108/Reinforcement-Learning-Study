#choose action 
#action are choosen by epsilon greedy method

def choose_action(state,epsilon):
    if np.random.rand()< epsilon:
        return np.random.randint(env.action_space.n)
    return np.argmax(Q[state])

# core of monte carlo
G=0
for t in range(episode_length-1 ,-1,-1):
    G = GAMMA*G + episode_rewards[t] 

    state_t = episodes_states[t]
    action_t = episode_actions[t]

    return_sum[state_t,action_t] += G
    returns_count[state_t,action_t] += 1

    Q[state_t,action_t] = return_sum[state_t,action_t]/ returns_count[state_t,action_t]

    