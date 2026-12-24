"""Audit train/test group separation and label overlap."""
def audit(train_groups,test_groups,train_labels=None,test_labels=None):
    tr=set(train_groups); te=set(test_groups)
    if not tr or not te: raise ValueError("both splits must contain groups")
    overlap=sorted(tr&te,key=str)
    report={"train_groups":len(tr),"test_groups":len(te),"overlap_groups":overlap,"group_leakage":bool(overlap)}
    if train_labels is not None or test_labels is not None:
        if train_labels is None or test_labels is None: raise ValueError("provide both label lists")
        report["train_labels"]=sorted(set(train_labels),key=str)
        report["test_labels"]=sorted(set(test_labels),key=str)
        report["unseen_test_labels"]=sorted(set(test_labels)-set(train_labels),key=str)
    return report
