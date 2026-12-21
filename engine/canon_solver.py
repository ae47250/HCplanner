"""The same plan whatever the order the model was built in (to-do DET, Dec 21, 2026).

HiGHS's answer among equally good plans depends on the order of the model's rows and of the terms in each row.
The engine builds many rows by looping over Python sets, whose order changes with PYTHONHASHSEED and with any
unrelated change to the course list. PuLP already sends the columns sorted by variable name; this solver also sends
the rows in a canonical order (by their content, never by the order they were added) and the terms of each row
sorted by column. Every engine solve goes through it, so no loop anywhere can change the answer by its order.
"""
import pulp
import highspy

class CanonicalHiGHS(pulp.HiGHS):
    def buildSolverModel(self, lp):
        inf = highspy.kHighsInf
        obj_mult = -1 if lp.sense == pulp.constants.LpMaximize else 1
        for i, var in enumerate(lp.variables()):  # sorted by name (PuLP)
            lb, ub = var.lowBound, var.upBound
            lp.solverModel.addCol(obj_mult * lp.objective.get(var, 0.0), -inf if lb is None else lb, inf if ub is None else ub, 0, [], [])
            var.index = i
            if var.cat == pulp.constants.LpInteger and self.mip:
                lp.solverModel.changeColIntegrality(var.index, highspy.HighsVarType.kInteger)
        rows = []
        for constraint in lp.constraints.values():
            items = tuple(sorted((var.index, coef) for var, coef in constraint.items() if coef != 0))
            lb, ub = constraint.getLb(), constraint.getUb()
            rows.append((items, -inf if lb is None else lb, inf if ub is None else ub))
        for items, lb, ub in sorted(rows):
            idx = [i for i, _ in items]; val = [c for _, c in items]
            lp.solverModel.addRow(lb, ub, len(idx), idx, val)
