type Flavor = "foam" | "dirty" | "espresso";

interface Cup {
  flavor: Flavor;
  temperature: number;
}

const DEFAULT_TEMP = 65;

function brew(flavor: Flavor): Cup {
  // Keep the milk warm.
  return { flavor, temperature: DEFAULT_TEMP };
}

const cup = brew("foam");
console.log(`Serving ${cup.flavor}`);
