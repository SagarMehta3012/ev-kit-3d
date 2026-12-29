# EV Powertrain Kit Lab 3D

An interactive 3D simulator of an electric two-wheeler powertrain training kit. The kit starts as a closed trolley case. Learners click OPEN, fit the parts, join the sockets with cords, switch the kit ON, run the motor and measure voltage and current, all in the browser.

**Open the live app:** https://ev-kit-3d.streamlit.app

![The kit as a closed trolley case with the OPEN button](docs/trolley.png)

![The 3D kit with the reference wiring in place and the motor running](docs/screenshot.png)

## Who it is for

ITI and B.Tech learners, and trainers who want to show or practise EV wiring before working on the real kit.

## What you can do

- **Open the case.** Click OPEN and the trolley lies down on the bench and opens. Close kit packs it again.
- **Look at the kit from any side.** Drag to turn it, scroll or pinch to zoom.
- **Build it.** Fit 29 parts, then join the sockets with BS-2 and BS-4 cords.
- **Learn why.** A card explains the reason for each connection.
- **Work safely.** Cords stay locked until the reset switch, breaker and key are OFF.
- **Run it.** Use the throttle, brakes, speed modes, lights, indicators and horn.
- **Measure.** Use a multimeter, a clamp meter and a controller testing kit.
- **See the current.** Moving dots show the path and direction in every live cord.
- **Practise.** Open any of the 28 practicals. The kit then shows only the cords of that practical.
- **Find faults.** Set a fault and find it with the meters.

A step-by-step guide starts when the case opens for the first time. You can open it again from Help (?).

## Switch order

| Action | Order |
|---|---|
| Switch ON | Reset switch, breaker, key |
| Switch OFF | Key, breaker, reset switch |

## Files

| File | What it is |
|---|---|
| `index.html` | The complete simulator in one file |
| `streamlit_app.py` | Shows the simulator full screen in Streamlit |
| `requirements.txt` | The Streamlit version to install |
| `docs/` | The pictures on this page |

## Run it on your computer

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

You can also open `index.html` directly in a browser.

## Update the online app

Replace `index.html` in this repository and commit. The online app then uses the new file.

## Please note

- The readings are example values for learning. They are not measurements from a real kit.
- The simulator does not replace safety training. Always follow your lab's safety rules on the real 48 V kit.
- It needs a browser with 3D graphics (WebGL) switched on.

## Built with

- HTML, CSS and JavaScript
- [three.js](https://threejs.org) for the 3D drawing (MIT License)
- [Streamlit](https://streamlit.io) for hosting
