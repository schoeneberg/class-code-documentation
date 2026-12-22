

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.


Convenience functions
^^^^^^^^^^^^^^^^^^^^^

These are convenience functions for you to get to your favorite quantities faster.

.. hint :: These properties return an object called ``CallableFloat``, which inherits from float but allows old syntax with ``quantity()`` to persist, i.e., ``cosmo.h`` and ``cosmo.h()`` both work. In case you have any trouble with this special object (which should not occur), please report this to the developers. In any case, you can just do ``float(quantity)`` to make it a normal floating point number.



.. py:property:: Omega_nu

   Fractional density of non-cold dark matter (massive neutrinos) today, :math:`\Omega_\nu = \rho_{\nu,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_m

   Fractional non-relativistic matter density today, :math:`\Omega_m = \rho_{m,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_r

   Fractional radiation density today, :math:`\Omega_r = \rho_{r,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_Lambda

   Effective fractional contribution of the cosmological constant to the energy density today, :math:`\Omega_\Lambda = \rho_{\Lambda,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_g

   Fractional photon density today, :math:`\Omega_g = \rho_{g,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_b

   Fractional baryon density today, :math:`\Omega_b = \rho_{b,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: omega_b

   Reduced fractional baryon density today, :math:`\omega_b = \Omega_b h^2`.

.. py:property:: Omega_k

   Effective fractional contribution of spatial curvature to the energy density today, :math:`\Omega_k = \rho_{k,0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_cdm

   Fractional cold dark matter density today, :math:`\Omega_{\mathrm{cdm}} = \rho_{\mathrm{cdm},0} / \rho_{\mathrm{crit},0}`.

.. py:property:: Omega_fld

   Fractional dark-energy fluid density today, :math:`\Omega_{\mathrm{fld}} = \rho_{\mathrm{fld},0} / \rho_{\mathrm{crit},0}`.

.. py:property:: H0

   Hubble constant today in units of :math:`\mathrm{km/s/Mpc}`.

.. py:property:: h

   Reduced Hubble constant today, :math:`h = H_0 / (100\,\mathrm{km/s/Mpc})`.

.. py:property:: age

   Total physical age of the universe today in gigayears (Gyr).

.. py:property:: z_eq

   Dimensionless redshift at matter-radiation equality, :math:`z_{\mathrm{eq}} = 1 / a_{\mathrm{eq}} - 1`. This redshift is found by equating :math:`\rho_\mathrm{m}(z_{\mathrm{eq}}) = \rho_\mathrm{r}(z_{\mathrm{eq}})` and is correctly taking into account non-trivial mattter/radiation evolution.

.. py:property:: k_eq

   Comoving wavenumber matching the Hubble horizon at matter-radiation equality, :math:`k_{\mathrm{eq}} = a_{\mathrm{eq}} H_{\mathrm{eq}}` (in :math:`\mathrm{Mpc}^{-1}`).

.. py:property:: Neff

   Effective neutrino number :math:`N_{\mathrm{eff}}` (dimensionless), parametrizing radiation density in the early universe before non-cold dark matter becomes non-relativistic (standard value is 3.044).

.. py:property:: T_cmb

   CMB photon temperature today (:math:`z = 0`) in Kelvin (K) (standard value is 2.7255).

.. py:property:: tau_reio

   Thomson scattering optical depth :math:`\tau_{\mathrm{reio}}` integrated from reionization to today. Reionization is set to the global minimum of the free electron fraction :math:`x_e(z)`. It is the mean number of Thomson re-scatterings experienced by a CMB photon during reionization, :math:`\tau_\mathrm{reio} = \int_{\eta_*}^{\eta_0} \frac{a \sigma_T n_e}{R}`.

.. py:property:: z_reio

   The redshift corresponding to the time at which the optical depth reaches the value :math:`\tau_{\mathrm{reio}}` (see :py:attr:`tau_reio`). This is also approximately the redshift of the global minimum of the free electron fraction :math:`x_e(z)`.

.. py:property:: rs_drag

   Comoving sound horizon at the baryon drag epoch (in Mpc), defined where the baryon-rescaled optical depth crosses unity. This baryon optical depth is obtained by integrating the Thomson scattering rate of baryons, that is, the Thomson scattering rate of photons rescaled by
   :math:`1/R`, where :math:`R = \frac{3 \rho_b}{4 \rho_\gamma}`:

   .. math::

      \tau_b(\eta) = \int_{\eta}^{\eta_0} \frac{\dot{\kappa}}{R}\, d\eta'
                   = \int_{\eta}^{\eta_0} \frac{4 \rho_\gamma}{3 \rho_b}\, \dot{\kappa}\, d\eta'

.. py:property:: theta_s_100

   Angular scale of the sound horizon at recombination multiplied by 100 (dimensionless), with recombination defined as the time where the photon visibility function reaches its peak, :math:`z_\mathrm{rec} = \arg\max_z \left[ \left|\frac{d\kappa}{dz}\right| \exp\bigl(-\kappa(z)\bigr) \right]` with Thompson scattering rate :math:`\dot{\kappa}`. Explicitly, it is the ratio of the sound horizon and the angular diameter distance at recombination:

   .. math::

      100\,\theta_s = 100\,d_s(z_{\mathrm{rec}}) / d_A(z_{\mathrm{rec}}) = 100\,r_s(z_{\mathrm{rec}}) / r_A(z_{\mathrm{rec}})

   Here :math:`d(z)` are the physical distances, and :math:`r(z)` are the comoving distances.

.. py:property:: theta_star_100

   Angular scale of the sound horizon at photon decoupling multiplied by 100 (dimensionless), :math:`100\,\theta_* = 100\,r_s(z_*) / r_A(z_*)`, with decoupling defined where the photon optical depth crosses unity, :math:`\kappa(z_*) = \int_{0}^{z_*} \frac{\mathrm{d}\kappa}{\mathrm{d}z}\, \mathrm{d}z = 1` with Thompson scattering rate :math:`\dot{\kappa}`. See also :py:attr:`theta_s_100`.

.. py:property:: n_s

   Dimensionless scalar spectral tilt :math:`n_s` of the primordial curvature power spectrum.

.. py:property:: sigma8

   Dimensionless root-mean-square matter density fluctuation :math:`\sigma_8` smoothed in spheres of radius :math:`R = 8\,h^{-1}\,\mathrm{Mpc}` at :math:`z = 0`; requires ``mPk`` in the requested outputs.

.. py:property:: sigma8_cb

   Dimensionless root-mean-square CDM-plus-baryon density fluctuation :math:`\sigma_{8,\mathrm{cb}}` smoothed in spheres of radius :math:`R = 8\,h^{-1}\,\mathrm{Mpc}` at :math:`z = 0`; requires ``mPk`` in the requested outputs.

.. py:property:: S8

   Dimensionless clustering parameter :math:`S_8 = \sigma_8 (\Omega_\mathrm{m} / 0.3)^{1/2}`, the root mean square (rms) of the relative density fluctuation of
   total matter in spheres of radius :math:`R = 8\,h^{-1}\,\mathrm{Mpc}` at :math:`z = 0` multiplied by :math:`(\Omega_\mathrm{m} / 0.3)^{1/2}`. See also :py:attr:`sigma8`.

.. py:property:: nonlinear_method

   Method that is being used to compute non-linear corrections (as an integer, see the corresponding enum in the C code to check for the correspondence.

.. py:property:: density_factor

   Returns the factor to convert from the CLASS units of density,
   :math:`\frac{8\pi G}{3c^2}\rho` in :math:`\text{Mpc}^{-2}`,
   to the actual density :math:`\rho` in :math:`\text{kg}/\text{m}^3` (SI units)

.. py:property:: Mpc_to_m

   Factor to convert from Megaparsecs (Mpc) to meters (m)
   (factor defined internally in CLASS)

.. py:property:: kg_to_eV

   Factor to convert from kilograms (kg) to electron-volts (eV) when using natural units (inferred from factors defined internally in CLASS)

.. py:property:: c

   Speed of light in m/s (factor defined internally in CLASS)

.. py:property:: kgm3_to_eVMpc3

   Factor to convert from kilograms per meter cube (:math:`\text{kg}/\text{m}^3`) to electron-volts per Megaparsec cube (:math:`\text{eV}/\text{Mpc}^3`) when using natural units

.. py:property:: kg_to_Msol

   Factor to convert from kilograms to solar masses

.. py:property:: kgm3_to_MsolMpc3

   Factor to convert from kilograms per meter cube (:math:`\text{kg}/\text{m}^3`) to solar mass per Megaparsec cube (:math:`M_\odot/\text{Mpc}^3`)

.. py:property:: Cl_unit

   Factor to convert from unitless :math:`C_\ell` into ones of units :math:`[\mu\mathrm{K}^2]`. To convert to :math:`D_\ell` (which are often displayed), you will need additionally a factor of :math:`\ell (\ell+1)/(2 \pi)`, see :py:attr:ell_factor:
