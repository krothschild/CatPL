# Models

`backhaul_link_budget.sysml` is the small SysML v2 model printed in Appendix G of the book: the 23 GHz backhaul link of Worked Example 17.3, with its fade-margin requirement. It parses and resolves against the SysML v2 standard library with the OpenMBEE SysML Toolkit, for example through the `sysml` Python SDK:

```python
from sysml import Model, standard_library
m = Model.from_toolkit("backhaul_link_budget.sysml", library_dir=standard_library())
print(m.resolve("BackhaulLinkBudget::tier4096Margin"))
```

Try changing both antenna gains from 41.0 to 38.5 dBi (0.45 m antennas): the margin falls from 19.2 to 14.2 dB and the requirement (at least 18.3 dB) is no longer satisfied.
