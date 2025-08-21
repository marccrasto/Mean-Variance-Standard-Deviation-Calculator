import numpy as np

def calculate(list):

    if len(list) < 9:
        raise ValueError('List must contain nine numbers.')

    input = np.array(list).reshape(3,3)

    calculations = {
        'mean': [],
        'variance': [],
        'standard deviation': [],
        'max': [],
        'min': [],
        'sum': []
    }

    calculations['mean'].append(np.mean(input, axis=0).tolist())
    calculations['mean'].append(np.mean(input, axis=1).tolist())
    calculations['mean'].append(np.mean(np.array(list)))
    
    calculations['variance'].append(np.var(input, axis=0).tolist())
    calculations['variance'].append(np.var(input, axis=1).tolist())
    calculations['variance'].append(np.var(np.array(list)))

    calculations['standard deviation'].append(np.std(input, axis=0).tolist())
    calculations['standard deviation'].append(np.std(input, axis=1).tolist())
    calculations['standard deviation'].append(np.std(np.array(list)))
    
    calculations['max'].append(np.max(input, axis=0).tolist())
    calculations['max'].append(np.max(input, axis=1).tolist())
    calculations['max'].append(np.max(np.array(list)))
    
    calculations['min'].append(np.min(input, axis=0).tolist())
    calculations['min'].append(np.min(input, axis=1).tolist())
    calculations['min'].append(np.min(np.array(list)))
    
    calculations['sum'].append(np.sum(input, axis=0).tolist())
    calculations['sum'].append(np.sum(input, axis=1).tolist())
    calculations['sum'].append(np.sum(np.array(list)))
    
    return calculations

print(calculate([0,1,2,3,4,5,6,7,8]))