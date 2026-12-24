export const copy={
tag:'Hydraulic lab',title:'Which cycles need a second look?',
intro:'Review 518 held-out cycles. Move the confidence threshold to see the workload and the errors that would escape review.',
component:'Component',filter:'Show cycles',limit:'Review below',cases:'Cycle evidence',export:'Export results',empty:'No matching cycles. Change the filter or threshold.',
cycle:'Cycle',sensor:'Sensor',why:'Why this linear prediction?',
effect:'Three largest contributions to the logit gap between first and second choices. Negative values favor the runner-up. These are associations, not causes.',
compare:'Models across the full test split',method:'Model',accuracy:'Accuracy ↑',
explain:'Macro F1 gives every class equal weight. ECE measures the gap between confidence and accuracy. Both use the complete test set.',
note:'Historical lab data. CNN predictions are recorded. The linear model runs in the browser. Never use this demonstration to control equipment or predict failure dates.',
heads:['Cooler %','Valve %','Pump leakage','Accumulator (bar)'],
filters:['All','Low confidence','CNN errors','Disagreement','Unstable'],
cards:['Review queue','Missed errors','Retained accuracy','Disagreements'],
answers:['Observed','CNN','Linear'],flags:['Unstable','Stable'],pump:['None','Weak','Severe'],
models:['Class prior','Logistic regression','Extra Trees','Calibrated CNN']};
