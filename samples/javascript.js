const flavors = ["Foam", "Dirty", "Lungo", "Espresso", "Ristretto"];

export function findFlavor(name) {
  const match = flavors.find((flavor) => flavor.toLowerCase() === name.toLowerCase());
  if (!match) throw new Error(`Unknown flavor: ${name}`);
  return match;
}

console.log(findFlavor("foam"));
