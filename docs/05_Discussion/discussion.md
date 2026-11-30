# Discussion

Direct edge feeding does not by itself guarantee a 50 Ω patch input. Slot loading, board extent and source/reference definitions can change the response. The numerical study should assess these factors before attributing frequency shifts solely to slot length.

For an 8 GB computer, a resource-bounded preliminary mesh is useful, but convergence cannot be inferred from a low cell count. Preserve local slot/feed resolution, check power balance and compare independent refinements.

The source paper's waveguide feed differs from the current construction macro's discrete source. Reference-plane control and source-contact inspection are necessary for a defensible comparison.
