import tkinter as tk
import tkintermapview

root=tk.Tk()
root.geometry("800x600")
root.title("Google MapView")

map_widget=tkintermapview.TkinterMapView(root, width=800, height=600)
map_widget.pack(fil="both", expand=True)

map_widget.set_tile_server("Https://mt0.google.com/vt/lyrs=m&hl=tr&x={x}&y={y}&z={z}&s=Ga", max_zoom=22)

enlem=40.22662
boylam=28.87609
map_widget.set_position(enlem,boylam)

map_widget.set_zoom(15)
marker=map_widget.set_marker(enlem,boylam, text="baslangic konumu")

root.mainloop()