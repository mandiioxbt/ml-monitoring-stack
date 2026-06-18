import numpy as np

class DataDriftMonitor:
    def __init__(self, ref): self.ref = ref
    def psi(self, expected, actual, bins=10):
        bp = np.linspace(0, 1, bins+1)
        ep = np.histogram(expected, bins=bp)[0]/len(expected)+1e-6
        ap = np.histogram(actual, bins=bp)[0]/len(actual)+1e-6
        return np.sum((ap-ep)*np.log(ap/ep))
    def detect(self, new, thresh=0.2):
        return {c: self.psi(self.ref[c].values, new[c].values) > thresh for c in self.ref.columns}
