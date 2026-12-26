# How I taught a computer to tell electron showers apart

*Flick some blue paint at a wall. Now do it again, in much the same place. Pick a spot where the two splashes overlap. Could you tell which splash left more paint there?*

I’d take a step back. Up close, all I can see is blue. From further away, I might make out two thick patches and the spray of droplets around each.

I faced much the same puzzle in my master’s thesis on the planned Light Dark Matter Experiment (LDMX).

Inside the detector, an energetic electron sets off a cascade of particles called a shower. Send in two electrons and imagine peeling back the layers of sensors. Two distinct splashes of energy near the front can merge into one further in.

When the detector records several beam electrons in one brief interval, physicists call it pile-up. There may be hundreds of readings. Even a sensor cell that collects energy from two showers gives just one.

A more intense beam means more chances to see a rare collision. It also means more pile-up. Rejecting all such events would waste much of the beam.

I had one advantage over anyone staring at a painted wall. In a simulation I could look up how much energy each shower left in each cell.

I used those answers to train neural networks to reconstruct the showers. One network, a Transformer, could take a step back too. To interpret a single reading, it learnt how much weight to give the others, including clues from sensors along the incoming beam. I could give it a different number of readings each time, in any order.

At first, the network knew the electron count. Its task was to pick the shower that left the most energy in each cell. In new simulations with two electrons, the Transformer assigned about 84 per cent of the cell readings correctly. With three, it managed 75 per cent. The more the showers overlapped, the more mistakes it tended to make.

Then I left out the count. I built a network called TRACE to decide whether there were two electrons or three. It got that wrong just 17 times in 100,000 simulated test events.

Back at that spot of blue, could you go further and say how much paint came from each splash? TRACE still struggled to divide up the energy in a shared cell.

How useful are the clues from the incoming beam? The next student could train two networks on the same events, one with those clues and one without. I built software they can reuse for the whole job, from extracting readings and preparing examples to training and testing the networks.

I used only simulated data. I haven’t tested the models under the time pressure of deciding which events to keep.

Why take such care over ordinary electrons? Imagine a billiard ball glancing off an invisible one. The change in its speed and direction would betray the collision.

LDMX will fire electrons at a thin tungsten target and measure how their momentum changes. If the visible particles can’t account for the change, newly created dark matter particles might have carried momentum away.

Before I’d bet on an invisible billiard ball, I’d want to know what every visible one had done.
