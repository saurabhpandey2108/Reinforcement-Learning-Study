import gymnasium as gym 

#create environment 
env = gym.make("LunarLander-v3")

#sample an action

sample_action  = env.action_space.sample()
print("Sample Action:",sample_action)

#sample an observation
sample_observartion = env.observation_space.sample()
print("Sample Observation", sample_observartion)

# pip install "gymnasium[box2d]