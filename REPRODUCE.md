# Haze Lens · Reproducibility exercise

**The map is opened a week after a recorded reading. Is it a current observation?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/haze-lens/tree/71bc7da46f817f0ca49de9262bd2626b541cc381). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Trace the observation timestamp, source record and unit. Compare the displayed time with the capture time before interpreting the snapshot.

**Boundary of the conclusion**
A stored observation cannot establish present air quality.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/haze-lens/blob/71bc7da46f817f0ca49de9262bd2626b541cc381/README.md)

## Compare the workflow

Load the same dated, georeferenced air-quality observations. Retrieve the observation date, unit and location for each point.

Use [QGIS temporal layers](https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/vector_properties.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct readings and missed stale observations on a fixed answer key.
- **Scope** Use archived snapshots only. These observations are unsuitable for current exposure advice.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
0cb0e0e0b49ac98bc50f1f2d5167aa956599febb4d359147c530537255588ef6  README.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
