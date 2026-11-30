from pathlib import Path
from .analytics import subject_averages

def create_chart(records,path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError: raise RuntimeError("Matplotlib missing. Install with: python -m pip install matplotlib")
    if not records: raise ValueError("No records available. Add or import records first.")
    av=subject_averages(records); p=Path(path); p.parent.mkdir(parents=True,exist_ok=True)
    fig,ax=plt.subplots(figsize=(9,5)); ax.bar(list(av),list(av.values()))
    ax.set_title("CampusSolve - Average Marks by Subject"); ax.set_ylabel("Average mark (%)")
    ax.set_ylim(0,100); ax.tick_params(axis="x",rotation=18); ax.grid(axis="y",alpha=.25)
    fig.tight_layout(); fig.savefig(p,dpi=150); plt.close(fig); return p
