# Original analysis routines

Selected functions from the first implementation, lrg_consensus.py. These excerpts show the method and depend on the original analysis environment. Use [the standalone program](reproduce.py) for the limited offline replay.

~~~python
def half_unit(s):
    """Half a unit in the last printed digit of a decimal or e-notation string."""
    s = s.strip().lower()
    mant, _, exp = s.partition("e")
    mant = mant.lstrip("+-")
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return 0.5 * 10 ** (-dec) * 10 ** (int(exp) if exp else 0)

def compare_release(label, rel):
    r = read_release(rel)
    if r["status"] != "ok":
        return {"label": label, **r}
    rows, cov = r["rows"], r["cov"]
    n = len(rows)
    shape_ok = len(cov) == n and all(len(x) == n for x in cov)
    out = {"label": label, "status": "ok", "native_rows": rows, "shape_ok": shape_ok,
           "value_decimals": r["value_decimals"], "cov_mantissa_decimals": r["cov_mantissa_decimals"]}
    if not shape_ok:
        out["status"] = "investigate"
        out["reason"] = "covariance shape does not match the vector"
        return out
    out["max_asymmetry"] = max(abs(cov[i][j] - cov[j][i]) for i in range(n) for j in range(n))
    out["positive_definite_full"] = cholesky(cov) is not None
    idx = [i for i, x in enumerate(rows) if abs(x["z"] - PV["z_eff"]) < 1e-9]
    out["rows_at_zeff"] = idx
    if len(idx) != 3:
        out["status"] = "investigate"
        out["reason"] = "block at z_eff not found"
        return out
    names = [rows[i]["name"] for i in idx]
    mapped = [CONV["release_name_map"].get(nm) for nm in names]
    out["native_names_at_zeff"] = names
    out["mapped_to_paper"] = mapped
    out["native_order_matches_paper"] = mapped == NAMES
    if sorted(x for x in mapped if x) != sorted(NAMES):
        out["status"] = "investigate"
        out["reason"] = "name map incomplete"
        return out
    e56, e57 = PV["eq56"], PV["eq57"]
    key = {("DM_over_rd", "DM_over_rd"): "C11", ("DM_over_rd", "DH_over_rd"): "C12",
           ("DM_over_rd", "fsigma8"): "C13", ("DH_over_rd", "DH_over_rd"): "C22",
           ("DH_over_rd", "fsigma8"): "C23", ("fsigma8", "fsigma8"): "C33"}
    comp = []
    for a, ia in zip(mapped, idx):
        v = rows[ia]["value"]
        comp.append({"item": f"value {a}", "release": v, "printed": e56[a]["value"],
                     "pass": overlaps((v, v), iv(e56[a]["value"]))})
        sd = math.sqrt(cov[ia][ia])
        comp.append({"item": f"error {a}", "release": sd, "printed": e56[a]["err"],
                     "pass": overlaps((sd, sd), iv(e56[a]["err"]))})
    block = {}
    for (a, ia), (b, ib) in itertools.combinations_with_replacement(list(zip(mapped, idx)), 2):
        k = key.get((a, b)) or key.get((b, a))
        c = cov[ia][ib]
        block[k] = c
        comp.append({"item": f"cov {k}", "release": c, "printed": e57[k],
                     "pass": overlaps((c, c), iv(e57[k])), "rel_diff": (c - float(e57[k])) / float(e57[k])})
    others = [i for i in range(n) if i not in idx]
    out.update({"comparisons": comp, "all_pass": all(x["pass"] for x in comp),
                "max_abs_cross_cov_to_other_z": max((abs(cov[i][j]) for i in idx for j in others), default=0.0),
                "block_positive_definite": cholesky([[cov[i][j] for j in idx] for i in idx]) is not None,
                "block_by_paper_key": block,
                "values_by_paper_name": {a: rows[ia]["value"] for a, ia in zip(mapped, idx)}})
    if not out["all_pass"] or out["max_asymmetry"] > 0 or not out["block_positive_definite"]:
        out["status"] = "investigate"
        out["reason"] = "mismatch to the rounded print or failed symmetry/definiteness control; investigate before any severity"
    return out
~~~
