# %%
scores = [70, 80, 90, 100]

updated_scores = []

for score in scores:
    updated_scores.append(score + 5)

print(updated_scores)

import numpy as np
print(np.__version__)

scores = np.array([70, 80, 90, 100])
updated_scores = scores + 5
print(updated_scores)