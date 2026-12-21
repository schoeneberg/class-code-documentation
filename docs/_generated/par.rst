

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Other functions
^^^^^^^^^^^^^^^


.. py:property:: Omega_nu

   Return the fractional non-relativistic matter density today

.. py:property:: Omega_m

   Return the fractional non-relativistic matter density today

.. py:property:: Omega_r

   Return the fractional radiation density today

.. py:property:: Omega_Lambda

   Return the effective fractional contribution of the cosmological constant to the density today

.. py:property:: Omega_g

   Return the fractional photon density today

.. py:property:: Omega_b

   Return the fractional baryon density today

.. py:property:: omega_b

   Return the reduced fractional baryon density today

.. py:property:: Omega_k

   Return the effective fractional contribution of curvature to the density today

.. py:property:: Omega_cdm

   Return the fractional cold dark matter density today

.. py:property:: Omega_fld

   Return the fractional fluid density today

.. py:property:: H0

   Return the Hubble constant today in units of km/s/Mpc

.. py:property:: h

   Return the reduced Hubble constant today (=H0 in units of 100km/s/Mpc)

.. py:property:: age

   Return the age of the universe in Gigayears

.. py:property:: z_eq

   Return the redshift of the time of equality between radiation and matter (dimensionless)

.. py:property:: k_eq

   Return the wavenumber such that k=aH at the time of equality between radiation and matter (units of 1/Mpc)

.. py:property:: Neff

   Return the effective neutrino number N_eff (dimensionless) which parametrizes the density of radiation in the early universe, before non-cold dark matter particles become non-relativistic. Should be 3.044 in the standard model.

.. py:property:: T_cmb

   Return the photon temperature T_cmb (units of K) evaluated at z=0

.. py:property:: tau_reio

   Return the optical depth of reionization, which is the
   average number of re-scatterings any single CMB photon
   is subject to during re-ionization.

.. py:property:: z_reio

   Return the reionization redshift (dimensionless). This
   redshift is a free parameter in the analytic form assummed for
   the free electron fraction x_e(z). It is either passed by the
   user, or adjusted by CLASS using a shooting method in order to
   match a required value of the reionization optical depth.

.. py:property:: rs_drag

   Return the comoving sound horizon (units of Mpc) at baryon
   drag time. CLASS defines this time as the time when the baryon
   optical depth crosses 1. This baryon optical depth is obtained
   by integrating the Thomson scattering rate of baryons, that
   is, the Thomson scattering rate of photons rescaled by 1/R,
   where R = 3 rho_b / 4 rho_gamma.

.. py:property:: theta_s_100

   Return the angular scale of the sound horizon at recombination
   multiplied by 100 (in radians, that is, dimensionless). The
   function uses theta_s = d_s(z_rec)/d_a(t_rec) =
   r_s(z_rec)/r_a(z_rec), where the d are physical distances and
   the r are comoving distances. CLASS defines recombination as
   the time at which the photon visibility function reaches its maximum.

.. py:property:: theta_star_100

   Return the angular scale of the sound horizon at photon
   decoupling multiplied by 100 (in radian, that is,
   dimensionless). The function uses theta_s =
   d_s(z_star)/d_a(t_star) = r_s(z_star)/r_a(z_star), where the d
   are physical distances and the r are comoving distances. CLASS
   defines decoupling as the time at which the photon optical
   depth crosses one.

.. py:property:: n_s

   Return the scalar tilt n_s (dimensionless) of the primordial scalar spectrum

.. py:property:: sigma8

   Return sigma8 (dimensionless), the root mean square (rms) of the relative density fluctuation of
   total matter in spheres of radius R= 8 h/Mpc at z=0.
   To compute this, one needs that the 'ouput' field contains at least 'mPk'.

.. py:property:: sigma8_cb

   Return sigma8_cb (dimensionless), the root mean square (rms) of the relative density fluctuation of
   CDM+baryons in spheres of radius R= 8 h/Mpc at z=0
   To compute this, one needs that the 'ouput' field contains at least 'mPk'.

.. py:property:: S8

   Return S8 = sigma8*(Omega_m/0.3)^0.5 (dimensionless), the root mean square (rms) of the relative density fluctuation of
   total matter in spheres of radius R= 8 h/Mpc at z=0 multiplied by (Omega_m/0.3)^0.5

.. py:property:: nonlinear_method

   Return which method is being used to compute non-linear corrections (as an integer, see the corresponding enum in the C code to check for the correspondence.

.. py:property:: density_factor

   Returns the factor to convert from the CLASS units of density, (8piG/3c^2 rho) in Mpc^-2,
   to the actual density rho in kg/m^3 (SI units)

.. py:property:: Mpc_to_m

   Returns the factor to convert from Megaparsecs (Mpc) to meters (m)
   (factor defined internally in CLASS)

.. py:property:: kg_to_eV

   Returns the factor to convert from kilograms (kg) to electron-volts (eV) when using natural units (inferred from factors defined internally in CLASS)

.. py:property:: c

   Returns the speed of light in m/s (factor defined internally in CLASS)

.. py:property:: kgm3_to_eVMpc3

   Returns the factor to convert from kilograms per meter cube (kg/m^3) to electron-volts per Megaparsec cube (eV/Mpc^3) when using natural units

.. py:property:: kg_to_Msol

   Returns the factor to convert from kilograms to solar masses

.. py:property:: kgm3_to_MsolMpc3

   Returns the factor to convert from kilograms per meter cube (kg/m^3) to solar mass per Megaparsec cube (Msol/Mpc^3)
