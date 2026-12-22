# z = (x1w1)+(x2w2) + b

inputs = [2,3]
weights = [0.5,0.8]
bias = 1

weighted_sum = 0

for i in range(len(inputs)):
    weighted_sum += inputs[i] * weights[i]
    
output = weighted_sum + bias

print("Weighted Sum :: ",weighted_sum)
print("Neuron output :: ",output)