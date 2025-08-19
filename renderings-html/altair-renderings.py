#| renderings: [light, dark]
import altair as alt
import pandas as pd
import numpy as np
alt.renderers.enable('html')
r=np.arange(0,2,.01)
t=2*np.pi*r
chart = (alt.Chart(pd.DataFrame(
 {'x':r*np.cos(t),'y':r*np.sin(t),
  'i':range(len(r))}
)).mark_line(color='blue')
 .encode(x='x',y='y',order='i')
 .properties(width=400,height=400))
alt.theme.enable('light_theme')
chart.show()
alt.theme.enable('dark_theme')
chart.show()