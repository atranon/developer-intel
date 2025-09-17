from .schemas import Report, Candidate
from jinja2 import Template
import json

MARKDOWN_TMPL = Template("""
# Candidate Report: {{ candidate.name or candidate.id }}

## Scores
{% for cat, score in report.scores.__dict__.items() -%}
- **{{cat.title()}}**: {{score.score}}
{% endfor %}

## Evidence
{% for cat, score in report.scores.__dict__.items() -%}
### {{cat.title()}}
{% for ev in score.evidence -%}
- [{{ev.url}}]({{ev.url}}) — {{ev.snippet}}
{% endfor %}
{% endfor %}
""")

def render_markdown(report: Report) -> str:
    return MARKDOWN_TMPL.render(candidate=report.candidate, report=report)

def render_json(report: Report) -> str:
    return json.dumps(report, default=lambda o: o.__dict__, indent=2)
