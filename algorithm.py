# action = choose_action(state,EPSILON)

# next_state, reward, done, truncated._ = env.step(action)

# next_state_discrete = discretize(next_state)

# if not(done or truncated):
#     td_target = reward + GAMMA*np.max(Q{next_state_discrete})
# else:
#     td_target = reward
# Q[state,action] += ALPHA*(td_target - Q[state,action])

# total_reward += reward

# state_next_state_discrete 
# step += 1
