# Engineering Long-Coherence Fluxonium Qubits

> Hardware-focused superconducting quantum computing research.

---

## Project Status

**Last Updated:** {{ last_updated }}

**Total Simulations:** {{ total_simulations }}

**Figures Generated:** {{ figures }}

**CSV Files:** {{ csv }}

---

# Device Parameters

| Parameter | Value |
|-----------|------:|
{% for p in parameters %}
| {{ p.Parameter }} | {{ p.Value }} {{ p.Units }} |
{% endfor %}

---

# Generated Figures

{% for fig in figures_list %}

## {{ fig.title }}

![]({{ fig.path }})

{% endfor %}

---

# Generated CSV Files

{% for file in csv_files %}
- {{ file }}
{% endfor %}

---

# Completed Simulations

{% for sim in simulations %}

- ✅ {{ sim }}

{% endfor %}

---

# Repository Structure

```text
{{ tree }}
```

---

Automatically generated using

```
python scripts/update_readme.py
```

Do not edit manually.