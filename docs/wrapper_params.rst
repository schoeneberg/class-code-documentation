Parameters
----------


 .. function:: get_current_derived_parameter(name)
  
  Return the corresponding parameter
  Available options (currently, as of Jun 2025)

  .. rubric:: Core and Derived Lambda-CDM Parameters
     :class: param-group-banner

  h
      Dimensionless Hubble parameter defined via :math:`H_0 = 100\,h\ \mathrm{km\,s^{-1}\,Mpc^{-1}}`.

  H0
      Present-day Hubble expansion rate :math:`H_0` in :math:`\mathrm{km\,s^{-1}\,Mpc^{-1}}`.

  Omega_Lambda
      Present-day dimensionless cosmological constant density parameter :math:`\Omega_{\Lambda,0}` (also written ``Omega0_Lambda``).

  Omega_m
      Present-day total matter density parameter :math:`\Omega_{m,0}` including baryons, cold dark matter, and massive neutrinos.

  omega_m
      Physical present-day matter density :math:`\omega_{m,0} = \Omega_{m,0} h^2`.

  tau_reio
      Thomson scattering optical depth :math:`\tau_{\mathrm{reio}}` integrated from reionization to today. Reionization is set to the global minimum of the free electron fraction :math:`x_e(z)`.

  z_reio
      Redshift :math:`z_{\mathrm{reio}}` at which the optical depth reaches :math:`\tau_{\mathrm{reio}}`.

  Neff
      Effective number of relativistic neutrino species :math:`N_{\mathrm{eff}}` in the early universe.

  m_ncdm_in_eV
      Mass in :math:`\mathrm{eV}` of the first (or sole) non-cold dark matter (massive neutrino) species.

  m_ncdm_tot
      Sum of the massive neutrino masses in :math:`\mathrm{eV}`, typically approximated from :math:`\Omega_{\mathrm{ncdm}} h^2 \cdot 93.14\ \mathrm{eV}`.

  YHe
      Primordial helium mass fraction :math:`Y_{\mathrm{He}}` produced during Big Bang nucleosynthesis.

  A_s
      Amplitude :math:`A_s` of the primordial scalar curvature power spectrum at the pivot scale.

  ln10^{10}A_s
      Log-amplitude of primordial scalar perturbations, :math:`\ln(10^{10} A_s)`.

  exp_m_2_tau_As
      Attenuated primordial scalar amplitude :math:`A_s e^{-2\tau_{\mathrm{reio}}}`.

  n_s
      Scalar spectral index :math:`n_s` of the primordial curvature power spectrum.

  n_e
      Number of hydrogen nuclei today in SI units of :math:`\mathrm{m}^{-3}`

  sigma8
      Root-mean-square total matter fluctuation amplitude smoothed in spheres of radius :math:`8\,h^{-1}\mathrm{Mpc}`.

  sigma8_cb
      Root-mean-square baryon-plus-CDM fluctuation amplitude smoothed in spheres of radius :math:`8\,h^{-1}\mathrm{Mpc}`.

  .. rubric:: Special times and associated quantities
     :class: param-group-banner

  age
      Cosmic age of the universe today in gigayears (:math:`\mathrm{Gyr}`).

  conformal_age
      Present-day conformal age (particle horizon) :math:`\tau_0` in :math:`\mathrm{Mpc}`.

  conf_time_reio
      Conformal time :math:`\tau` (in :math:`\mathrm{Mpc}`) evaluated at :math:`z_{\mathrm{reio}}`.

  z_eq
      Redshift :math:`z_{\mathrm{eq}}` at matter-radiation equality.

  a_eq
      Scale factor :math:`a_{\mathrm{eq}} = (1 + z_{\mathrm{eq}})^{-1}` at matter-radiation equality.

  k_eq
      Comoving wavenumber :math:`k_{\mathrm{eq}} = a_{\mathrm{eq}} H(a_{\mathrm{eq}})` entering the horizon at matter-radiation equality.

  H_eq
      Hubble expansion rate :math:`H(z_{\mathrm{eq}})` evaluated at matter-radiation equality.

  tau_eq
      Conformal time :math:`\tau_{\mathrm{eq}}` at matter-radiation equality.

  z_rec
      Redshift :math:`z_{\mathrm{rec}}` of recombination, which in CLASS is defined as the maximum of the visibility function.

  tau_rec
      Conformal time :math:`\tau_{\mathrm{rec}}` at recombination.

  rs_rec
      Comoving sound horizon :math:`r_s(z_{\mathrm{rec}})` at recombination.

  rs_rec_h
      Comoving sound horizon at recombination in :math:`h^{-1}\mathrm{Mpc}` units, :math:`r_{s,\mathrm{rec}} h`.

  ds_rec
      Physical (proper) sound horizon at recombination, :math:`a_{\mathrm{rec}} r_{s,\mathrm{rec}}`.

  ds_rec_h
      Physical sound horizon at recombination in :math:`h^{-1}\mathrm{Mpc}` units, or equivalently :math:`a_{\mathrm{rec}} r_{s,\mathrm{rec}} h`.

  ra_rec
      Comoving angular diameter distance :math:`r_a(z_{\mathrm{rec}})` to recombination.

  ra_rec_h
      Comoving angular diameter distance to recombination scaled by :math:`h`, :math:`r_{a,\mathrm{rec}} h`.

  da_rec
      Physical angular diameter distance to recombination, :math:`a_{\mathrm{rec}} r_{a,\mathrm{rec}}`.

  da_rec_h
      Physical angular diameter distance to recombination scaled by :math:`h`, :math:`a_{\mathrm{rec}} r_{a,\mathrm{rec}} h`.

  theta_s_100
      Angular sound horizon at recombination scaled by 100, :math:`100\,\theta_s` (also written ``100*theta_s``).

  z_star
      Redshift :math:`z_*` of photon decoupling (last scattering surface, where optical depth reaches unity).

  tau_star
      Conformal time :math:`\tau_*` at photon decoupling.

  rs_star
      Comoving sound horizon :math:`r_s(z_*)` at photon decoupling.

  ds_star
      Physical sound horizon at photon decoupling, :math:`a_* r_{s,*}`.

  ra_star
      Comoving angular diameter distance :math:`r_a(z_*)` to photon decoupling.

  da_star
      Physical angular diameter distance to photon decoupling, :math:`a_* r_{a,*}`.

  theta_star_100
      Angular sound horizon at decoupling scaled by 100, :math:`100\,\theta_*` (also written ``100*theta_star``).

  rd_star
      Comoving photon damping (Silk) scale :math:`r_d(z_*)` at decoupling (requires ``'compute_damping_scale':'yes'`` to be set).

  z_d
      Redshift :math:`z_d` of the baryon drag epoch (where the baryon optical depth reaches 1).

  tau_d
      Conformal time :math:`\tau_d` at the baryon drag epoch.

  rs_d
      Comoving sound horizon :math:`r_d = r_s(z_d)` at the baryon drag epoch.

  rs_d_h
      Comoving drag-epoch sound horizon in :math:`h^{-1}\mathrm{Mpc}` units, or equivalently :math:`r_d h`.

  ds_d
      Physical sound horizon at the drag epoch, :math:`a_d r_d`.

  ds_d_h
      Physical drag-epoch sound horizon in :math:`h^{-1}\mathrm{Mpc}` units, or equivalently :math:`a_d r_d h`.

  .. rubric:: Extended and Non-Standard Cosmology Parameters
     :class: param-group-banner

  Omega0_fld
      Present-day dimensionless density parameter :math:`\Omega_{\mathrm{fld},0}` of a dynamical dark-energy fluid.

  xi_idr
      Temperature ratio :math:`\xi_{\mathrm{idr}} = T_{\mathrm{idr}} / T_{\mathrm{cmb}}` between interacting dark radiation and CMB photons.

  N_dg
      Effective dark-radiation contribution relative to photons, :math:`N_{\mathrm{dg}} = \frac{\Omega_{\mathrm{idr},0}}{\Omega_{\gamma,0}} \frac{8}{7} \left(\frac{11}{4}\right)^{4/3}`.

  Gamma_0_nadm
      Dimensionless dark-matter-dark-radiation interaction rate proxy, :math:`\Gamma_{0,\mathrm{nadm}} = a_{\mathrm{idm\_dr}} \frac{4}{3} \Omega_{\mathrm{idr},0} h^2`.

  a_dark
      Interaction/coupling strength parameter ``a_idm_dr`` governing dark-sector scattering in interacting dark-matter models.

  .. rubric:: Inflationary Parameters
     :class: param-group-banner

  alpha_s
      Running of the scalar spectral index, :math:`\alpha_s = d n_s / d\ln k`.

  beta_s
      Running of the running of the scalar spectral index, :math:`\beta_s`.

  r
      Tensor-to-scalar ratio :math:`r` evaluated at the pivot scale :math:`k_p = 0.05\ \mathrm{Mpc}^{-1}`.

  r_0002
      Tensor-to-scalar ratio :math:`r` evaluated at :math:`k = 0.002\ \mathrm{Mpc}^{-1}`.

  n_t
      Tensor spectral index :math:`n_t` of the primordial gravitational-wave power spectrum.

  alpha_t
      Running of the tensor spectral index, :math:`\alpha_t = d n_t / d\ln k`.

  V_0
      Zero-th derivative (value) :math:`V(\phi)` of the inflaton potential at the reference field value.

  V_1
      First derivative :math:`V'(\phi) = dV/d\phi` of the inflaton potential.

  V_2
      Second derivative :math:`V''(\phi) = d^2V/d\phi^2` of the inflaton potential.

  V_3
      Third derivative :math:`V'''(\phi) = d^3V/d\phi^3` of the inflaton potential.

  V_4
      Fourth derivative :math:`V''''(\phi) = d^4V/d\phi^4` of the inflaton potential.

  epsilon_V
      First potential slow-roll parameter :math:`\epsilon_V = \frac{M_{\mathrm{Pl}}^2}{2}\left(\frac{V'}{V}\right)^2`.

  eta_V
      Second potential slow-roll parameter :math:`\eta_V = M_{\mathrm{Pl}}^2 \frac{V''}{V}`.

  ksi_V^2
      Third-order slow-roll parameter :math:`\xi_V^2 = M_{\mathrm{Pl}}^4 \frac{V' V'''}{V^2}`.

  phi_min
      Minimum inflaton field value :math:`\phi_{\min}` over the sampled or observable range.

  phi_max
      Maximum inflaton field value :math:`\phi_{\max}` over the sampled or observable range.

  .. rubric:: Spectral Distortion Parameters
     :class: param-group-banner

  g_sd
      CMB spectral distortion amplitude associated with the :math:`g`-type (temperature-shift) basis function.

  y_sd
      CMB Compton :math:`y`-distortion amplitude characterizing late-epoch thermalization departures.

  mu_sd
      CMB chemical-potential :math:`\mu`-distortion amplitude characterizing early-epoch energy injection.

 .. function:: get_current_derived_parameters(names)
  
  Return the derived parameters for an input list of parameters as a dictionary. See also :func:`get_current_derived_parameter`

.. include:: _generated/par.rst



