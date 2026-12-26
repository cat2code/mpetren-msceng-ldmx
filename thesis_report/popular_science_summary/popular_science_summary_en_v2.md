# Separating electron showers in the search for dark matter

*How do you spot a particle that leaves no trace? For my master’s thesis, I used machine learning to untangle the traces that ordinary electrons leave in a simulated detector.*

Imagine playing billiards with one invisible ball. Halfway across the table, the cue ball suddenly veers off course. From its speed and direction before and after the collision, you can work out how much momentum it gave the invisible ball.

Dark matter gives itself away through its gravitational pull on galaxies. We still don’t know what it’s made of. The planned Light Dark Matter Experiment (LDMX) will search for very light dark matter particles by firing electrons at a thin sheet of tungsten.

Physicists will measure how each electron’s momentum changes. If a large change can’t be explained by the other particles we see, something invisible may have carried away the missing momentum. We could also have overlooked an ordinary particle.

The more electrons we send through the target, the better our chances of seeing a rare collision. But a more intense beam also makes the detector more likely to record several electrons in the same brief interval. Physicists call this pile-up. Discarding all such events would waste much of the beam.

An energetic electron can set off a cascade of particles, or shower, inside the detector. Layers of tiny cells measure the energy these particles leave behind. Showers can overlap like two splashes of red paint. Where both deposit energy in one cell, we get a single reading.

Which electron’s shower left the most energy in that cell? To tackle this reconstruction problem, I trained two types of neural network, a Transformer and GravNet. Simulations let me trace each deposit back to its source. That gave me training examples with known answers.

The number of readings varies from one event to the next. You can shuffle the list without changing the pattern in the detector. The networks learnt to group the readings by position and energy, with extra clues from sensors along the incoming beam.

I trained separate networks for two electrons and for three, so each knew the count in advance. In new simulations with two electrons, the Transformer assigned about 84 per cent of the cell readings to the right shower. With three, the figure fell to 75 per cent. GravNet gave similar results. The more the showers overlapped, the harder they generally were to separate.

Could a network also tell two electrons from three? A model I named TRACE got the count wrong just 17 times in 100,000 simulated test events. Working out how much energy each shower had left in a shared cell proved much harder.

I also built software that extracts readings from LDMX simulations and prepares training examples. The next student with an idea for separating showers can use it to train and test a new model on exactly the same events as mine.

I tested the models offline on simulated data. If they work on real data and prove fast enough to help decide which events to keep, LDMX could put more of its beam to use in the search for dark matter.
