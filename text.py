from ursina import *
app=Ursina()

text=Text(text="Shawn",
    color=color.rgb(0,255,255),
    background=True
    )
text.background.color=color.red
app.run()