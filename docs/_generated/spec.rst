

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

CMB
^^^


.. py:function:: ell_factor(lmax , unit)

   Factor to go from :math:`C_\ell` to :math:`D_\ell = C_\ell \cdot \ell(\ell+1)/(2\pi)`.

   :param lmax: Define the maximum l for which the factor will be computed. If not passed, uses the internally stored maximum l
   :param unit: Whether the factor should include the conversion from dimensionless to units :math:`[\mu\mathrm{K}^2]`, see also :py:attr:`Cl_unit`

.. py:function:: lensed_cl(lmax , nofail)

   Return a dictionary of the lensed CMB spectra :math:`C_\ell` for all modes requested in the ``output`` field

   * For ``output`` including ``tCl`` has the temperature autocorrelation (TT)
   * For ``output`` including ``pCl`` has the polarization auto/cross-correlations (EE, BB, EB)
   * For ``output`` including ``lCl`` has the lensing auto-correlations (PP)
   * If multiple options are present, also their cross-correlations are included, e.g. with ``tCl, pCl`` we also have TE

   The returned spectra are all dimensionless. The keys of the dictionary are: ``ell`` for the multipoles, and ``tt``, ``ee``, ``te``, ``bb``, ``pp``, ``tp`` for each spectrum type.

   .. hint ::
     This function requires that the 'ouput' field contains at least one of ``tCl``, ``pCl``, ``lCl``, and that ``lensing`` is set to ``yes``.

   .. note ::
     The behavior of ``lmax`` is as follows:

     * If ``lmax`` is not passed (default), the spectra are returned up to the maximum multipole that was set through input parameters.
     * If ``lmax`` is passed, the code first checks whether it is smaller or equal to the maximum multipole that was set through input parameters.

       * If it is smaller or equal, the spectra are returned up to ``lmax``.
       * If it is larger and ``nofail=False`` (default), the function raises an error.
       * If it is larger and ``nofail=True``, the functiona asks CLASS to recompute the :math:`C_\ell`'s up to ``lmax``, and return the result up to ``lmax``.

   :param lmax: Define the maximum :math:`\ell` for which the :math:`C_\ell` will be returned (inclusively).
   :param nofail: Even if ``lmax`` is larger than expected from the user input, check and enforce the computation of the :math:`C_\ell` in the lensing module up to ``lmax``.

.. py:function:: raw_cl(lmax , nofail)

   Return a dictionary of the unlensed CMB spectra :math:`C_\ell` for all modes requested in the `output` field. See the :py:func:`lensed_cl` for the description of the inputs/outputs. The only difference to that function is that this one returns the :math:`C_\ell` without adding any lensing contributions.
Density
^^^^^^^


.. py:function:: density_cl(lmax , nofail)

   Return a dictionary of the dimensionless angular power spectra :math:`C_\ell` 
   of large scale structure observables, that is, density (e.g. from galaxy number count)
   and lensing potential (related to cosmic shear), for all the
   reshift bins defined by the user in input. If CMB temperature
   was also requested, this function also returns the
   density-temperature and lensing-temperature cross-correlation
   spectra.

   .. hint ::
     This function requires that the ``ouput`` field contains at least one of ``dCl``, ``sCl``.

   .. note ::
     The behavior of ``lmax`` is as follows:

     * If ``lmax`` is not passed (default), the spectra are returned up to the maximum multipole that was set through input parameters.
     * If ``lmax`` is passed, the code first checks whether it is smaller or equal to the maximum multipole that was set through input parameters.

       * If it is smaller or equal, the spectra are returned up to ``lmax``.
       * If it is larger and ``nofail=False`` (default), the function raises an error.
       * If it is larger and ``nofail=True``, the functiona asks CLASS to recompute the :math:`C_\ell`'s up to ``lmax``, and return the result up to ``lmax``.

   :param lmax: Define the maximum :math:`\ell` for which the :math:`C_\ell` will be returned (inclusively).
   :param nofail: Even if ``lmax`` is larger than expected from the user input, check and enforce the computation of the :math:`C_\ell` in the lensing module up to ``lmax``.
Power spectrum
^^^^^^^^^^^^^^


.. py:function:: get_pk_all(k , z , nonlinear , pk_output , cdmbar , z_axis_in_k_arr , interpolation_kind , interpolation)

   Return the power spectrum :math:`P_x(k,z)` (in :math:`\mathrm{Mpc}^3` units) for some quantity :math:`x` (see below)
   for wavenumbers :math:`k` (in 1/Mpc) and redshifts :math:`z` with arbitrary shape (including floats). By default, this returns the linear total matter power spectrum.

   The optional arguments control which power spectrum is output:

   * For the non-linear corrections, the following options are available and **mutually exclusive** (passing both throws ``CosmoSevereError``):

     * The optional argument ``nonlinear`` can be set to ``True`` for non-linear (default) or ``False`` for linear.
     * Alternatively, the new optional argument pk_output can be set to ``linear``, ``non_linear``, ``numerical_nowiggle`` or ``analytical_nowiggle``.
     The nonlinear power spectrum contains non-linear corrections, the ``numerical_nowiggle`` has the baryonic acoustic oscillations (BAO) removed using numerical methods, while ``analytical_nowiggle`` removes the BAO using analytical methods. We recommend checking the outputs of ``numerical_nowiggle`` or ``analytical_nowiggle`` for cosmologies with a strong impact on the BAO (such as ones with dark acoustic oscillations).

     .. hint ::

       The function by default returns the non-linear spectrum where available, and **silently** falls back to the linear spectrum otherwise. An explicit ``pk_output='non_linear'`` instead raises an error outside the non-linear regime.

   * The optional argument ``cdmbar`` can be set to ``False`` for total matter (default) or ``True`` for only cold dark matter+baryons. It makes a difference only in presence of massive neutrinos (``ncdm``).

   The optional argument interpolation controls how :math:`P_x(k,z)` is obtained for an array of :math:`k` values at a given :math:`z`.

   * If ``interpolation='fast'`` (default), :math:`P_x(k,z)` is evaluated once on CLASS's own internal :math:`k` grid (at the given :math:`z`),
     and then interpolated in :math:`\ln(k)` (using interpolation of kind ``interpolation_kind``) onto the requested :math:`k` values: this is fast (and typically suffices), but
     the result depends on the resolution of the internal :math:`k` grid, and :math:`k` must lie within its range.
   * If ``interpolation='accurate'``, :math:`P_x(k,z)` is instead evaluated within the CLASS C code at every single requested :math:`(k,z)`
     pair (same method as ``pk()``/``pk_cb()``/``pk_lin()``/``pk_cb_lin()``): this is slower (one CLASS call per point), but
     does not depend on ``interpolation_kind``, matches those (deprecated) scalar functions exactly, and also supports :math:`k` values
     below the internal grid's minimum (through CLASS's own extrapolation) and even :math:`k=0`.

   .. hint::

     * If ``k`` is a n-dimensional array of *equal shapes*, we assume it is a function of ``z`` and additional dependencies (for example :math:`k=k_obs(z, k, \mu)`). The optional argument ``z_axis_in_k_arr`` specifies the integer position of the ``z``-axis within the n-dimensional ``k`` array (default:0).
     * If ``k`` is a list of arrays (each with *different lengths*), we assume that each index of this list corresponds to a single redshift
     * If ``k`` is a single-dimensional array, assume that we should evaluate :math:`P_x(k,z)` with the same ``k`` array for each value of ``z``
     * Finally, if ``k`` is a single value, we assume that we should evaluate :math:`P_x(k,z)` with that wavenumber for each entry of ``z``.

     The shape of the output is adjusted corresponding to the given option

   .. note ::

     This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumbers, arbitrary shape
   :param z: Redshift array or value
   :param nonlinear: Whether to return the non-linear spectrum instead of the linear one. Mutually exclusive with ``pk_output``.
   :param pk_output: Type of requested spectrum: ``linear``, ``non_linear``, ``numerical_nowiggle`` or ``analytical_nowiggle``. Mutually exclusive with ``nonlinear``.
   :param cdmbar: Whether to return the CDM+baryon spectrum instead of the total matter one
   :param interpolation: Whether there should be a fast spline-based interpolation, or a slower call to CLASS for every single ``k`` value
   :param interpolation_kind: Flag for the interpolation kind, to be understood by the ``interp1d()`` function of the ``scipy.interpolate`` module (only relevant when ``interpolation='fast'``
   :param z_axis_in_k_arr: Position of the z_axis within the k array (only relevant when ``k`` is multi-dimensional)

.. py:function:: get_pk_and_k_and_z(nonlinear , only_clustering_species , h_units)

   Return different versions of the power spectrum :math:`P_x(k,z)` (in :math:`\mathrm{Mpc}^3` units) for some quantity :math:`x` together with the corresponding list
   wavenumber :math:`k` values (in 1/Mpc) and redshift :math:`z` values. 
   These :math:`k` and :math:`z` values are those defined internally in CLASS before interpolation. 
   This function is useful for building interpolators.

   * The optional argument ``nonlinear`` can be set to ``True`` for the non-linear (default) or ``False`` for the linear power spectrum.
   * The optional argument ``only_clustering_species`` can be set to ``False`` for total matter (default) or ``True`` for cold dark matter+baryons only. It makes a difference only in presence of massive neutrinos.
   * The optional argument ``h_units``, set to ``False`` by default, can be set to ``True`` to have :math:`P_x(k,z)` returned in :math:`(\mathrm{Mpc}/h)^3` units and to input :math:`k` in :math:`(h/\mathrm{Mpc})` units.
   The function returns a 2D grid of values for the power spectrum.

   .. note ::
     This function requires that the 'ouput' field contains at least 'mPk'.

   :param nonlinear: Whether to return the non-linear spectrum instead of the linear one
   :param only_clustering_species: Whether to return the cold dark matter+baryons spectrum instead of the total matter one
   :param h_units: Whether to use Mpc/h and h/Mpc units instead of Mpc and 1/Mpc
   :returns: Tuple ``(pk, k, z)`` containing

      - **pk**: Grid of power spectrum indexed as ``pk[index_k, index_z]``
      - **k**: Vector of wavenumbers indexed as ``k[index_k]``
      - **z**: Vector of redshifts indexed as ``k[index_z]``

.. py:function:: pk_tilt(k , z)

   Return the (numerically determined) logarithmic slope of the linear matter power
   spectrum, :math:`d \ln P / d \ln k` (dimensionless), at a given
   wavenumber :math:`k` (units of 1/Mpc) and redshift :math:`z`.

   .. hint ::
     This function requires that the ``output`` field contains at least ``mPk``.

   :param k: Wavenumber
   :param z: Redshift
Primary
^^^^^^^


.. py:function:: sigma(R , z , h_units)

   Return :math:`\sigma(R,z)`, the root mean square (rms) of the relative density fluctuation of
   total matter (dimensionless) in spheres of radius :math:`R` at redshift :math:`z`. If :math:`R= 8 h/\mathrm{Mpc}` this will be the usual :math:`\sigma_8(z)`.
   If the user passes a single value of :math:`R` and :math:`z`, the function returns :math:`\sigma(R,z)`.
   If the user passes an array of :math:`R` and/or :math:`z` values, the function sets the shape of the returned grid of :math:`\sigma(R,z)` accordingly.

   If ``h_units = False`` (default), :math:`R` is in unit of Mpc and :math:`\sigma_8(z)` is obtained for :math:`R = 8/h`.
   If ``h_units = True``, :math:`R` is in unit of Mpc/h and :math:`\sigma_8(z)` is obtained for :math:`R = 8`.

   .. hint ::
     This function requires that the ``output`` field contains at
     least ``mPk`` and that ``P_k_max_h/Mpc`` or ``P_k_max_1/Mpc`` are
     such that ``k_max`` is bigger or equal to 1 h/Mpc.

   :param R: Radius of the spheres in which the root-mean-square is computed (single value or array)
   :param z: Redshift (single value or array)
   :param h_units: Whether to use Mpc/h instead of Mpc for R

.. py:function:: sigma_cb(R , z , h_units)

   Return sigma_cb (CDM+baryon) for radius R and redhsift z

   Same as :py:func:`sigma`, but instead for cold dark matter + baryon species only.
Other functions
^^^^^^^^^^^^^^^


.. py:function:: scale_independent_growth_factor(z)

   Return the scale-independent growth factor :math:`D(z)` for CDM
   perturbations (dimensionless).  CLASS finds this quantity by
   solving the background equation :math:`D'' + a H D' + 3/2 a^2 \rho_M
   D = 0`, where ' stands for a derivative w.r.t conformal time,
   :math:`a` is the scale factor and :math:`H` the corresponding Hubble rate.
   Here :math:`D` is normalized to 1 today. 

   .. hint ::

     By default, in this equation, :math:`\rho_M`
     is obtained by summing over baryons and cold dark matter
     (possibly including interacting CDM), but **not** over
     ``rho_ncdm``. This means that in models with massive neutrinos D
     is a approximation for the growth factor in the small-scale
     (large-k) limit (the limit in which neutrinos free stream).

   :param z: Desired redshift

.. py:function:: scale_independent_growth_factor_f(z)

   Return the scale-independent growth rate :math:`f(z) = (d \ln D / d \ln
   a)` for CDM perturbations (dimensionless). See :py:func:`scale_independent_growth_factor`
   for the way that :math:`D(a)` is obtained.

   :param z: Desired redshift

.. py:function:: scale_dependent_growth_factor_f(k , z , h_units , nonlinear)

   Return the scale-dependent growth rate for total matter perturbations (dimensionless), namely :math:`f(k,z) = (d \ln delta_m / d \ln a)`.

   The growth rate is actually inferred from the matter power
   spectrum rather than from the `delta_m` perturbation directly, as:

   .. math ::

      f(k,z)= 1/2 * [d \ln P_m(k,a) / d \ln a] = - 0.5 * (1+z) * [d \ln P_m(k,z) / d z]

   where :math:`P_m(k,z)` is the total matter power spectrum. This is
   evaluated using a numerical derivative computed with the
   function ``UnivariateSpline`` of the module ``scipy.interpolate``
   (with option ``s=0`` in ``UnivariateSpline``).

   If ``h_units = False`` (default), k is in unit of 1/Mpc.
   If ``h_units = True``, k is in unit of h/Mpc.

   If ``nonlinear=False`` (default), estimate :math:`f(k,z)` from the linear power spectrum.
   If ``nonlinear=True``, estimate :math:`f(k,z)` from the non-linear power spectrum.

   This function requires that the ``output`` field contains at
   least ``mPk``. It also requires that the user asks for :math;`P(k,z)` at redshifts
   larger than 0 (see ``z_pk`` in the input options), or sets ``z_max_pk`` to a non-zero value.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: scale_dependent_growth_factor_f_cb(k , z , h_units , nonlinear)

   Return the scale-dependent growth rate of CDM+baryon at z

   Same as :py:func:`scale_dependent_growth_factor_f` but utilizing only the cold dark matter + baryon power spectrum :math:`P_\mathrm{cdm+b}(k,z)` instead.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: scale_dependent_growth_factor_D(k , z , h_units , nonlinear)

   Return the scale-dependent growth factor D for total matter perturbations (dimensionless).

   The growth factor is actually inferred from the matter power
   spectrum rather than from the :math:`delta_m` perturbation, as:

   .. math ::

      D(k,z) = \sqrt{\left[ P_\mathrm{m}(k,z)/P_\mathrm{m}(k,0) \right]}

   where :math:`P_m(k,z)` is the total matter power spectrum.

   If ``h_units = False`` (default), k is in unit of 1/Mpc.
   If ``h_units = True``, k is in unit of h/Mpc.

   If ``nonlinear=False`` (default), estimate D from the linear power spectrum.
   If ``nonlinear=True``, estimate D from the non-linear power spectrum.

   .. hint ::

     This function requires that the ``output`` field contains at least ``mPk``.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute D from the non-linear power spectrum instead of the linear one

.. py:function:: scale_dependent_growth_factor_D_cb(k , z , h_units , nonlinear)

   Return the scale-dependent growth factor of CDM+baryon at z

   Same as :py:func:`scale_dependent_growth_factor_D` but for cold dark matter and baryons only.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: scale_independent_f_sigma8(z)

   Return the scale-independent growth rate :math:`f(z)` multiplied by
   :math:`sigma_8(z)` (dimensionless). The scale-independent growth rate
   :math:`f(z)` is inferred from the scale-independent growth factor
   :math:`D(z)`, itself obtained by solving a background equation. In the end,
   this function just calls :py:func:`scale_independent_growth_factor_f` and 
   :py:func:`sigma`.

   :param z: Redshift (single value or array)

.. py:function:: effective_f_sigma8(z , z_step)

   Return the growth rate :math:`f(k,z)` estimated near :math:`k = 8 h/\mathrm{Mpc}` and multiplied by
   :math:`\sigma_8(z)` (dimensionless). The product is actually directly inferred from :math:`\sigma(R,z)` as:

   .. math ::

     \sigma_8(z) \cdot f(k=8h/\mathrm{Mpc},z) = d \sigma_8 / d \ln a = - (d \sigma_8 / dz) \cdot (1+z)

   In the general case the quantity (:math:`d sigma_8 / dz`) is inferred
   from the two-sided finite difference between ``z+z_step`` and
   ``z-z_step``. For ``z < z_step`` the step is reduced progressively
   down to ``z_step/10`` while sticking to a double-sided
   derivative. For ``z< z_step/10`` a single-sided derivative is used
   instead. (default: ``z_step=0.1``)

   The input z can be a single value or an array of values. The
   output has the same shape.

   :param z: Redshift (single value or array)
   :param z_step: Step in redshift space for the finite difference method

.. py:function:: effective_f_sigma8_spline(z , Nz)

   Return the growth rate :math:`f(k,z)` estimated near :math:`k = 8 h/\mathrm{Mpc}` and multiplied by
   :math:`\sigma_8(z)` (dimensionless). The product is actually directly inferred from :math:`\sigma(R,z)` as:

   .. math ::

     \sigma_8(z) \cdot f(k=8h/\mathrm{Mpc},z) = d \sigma_8 / d \ln a = - (d \sigma_8 / dz) \cdot (1+z)

   The derivative is inferred from a cubic spline method with ``Nz``
   points, using the ``CubicSpline().derivative()`` method of the
   ``scipy.interpolate`` module (``Nz=20`` by default).

   The input z can be a single value or an array of values. The
   output has the same shape.

   :param z: Redshift (single value or array)
   :param Nz: Number of samples for the spline method

.. py:function:: nonlinear_scales(z)

   Return the nonlinear scale for all redshifts :math:`z`, i.e. the scales :math:`k` at which non-linear corrections could still be computed, as defined by the criterion that :math:`\sigma(R=1/k,z)<1`. These correspond to the scales internally used in CLASS.

   :param z: Array of requested redshifts
   :returns: Tuple ``(k_nl, k_cb)`` containing

      - **k_nl**: Nonlinear scale inferred from total matter spectrum
      - **k_cb**: Nonlinear scale inferred from CDM+baryon spectrum

.. py:function:: get_pk_arrays(k , z , k_size , z_size , nonlinear)

   Fast function to get the power spectrum on a k and z array

   This function returns the linear or nonlinear matter power
   spectra of total matter and CDM+baryon on a grid of k and z
   values, letting the C function fourier_pks_at_kvec_and_zvec do
   the interpolation.

   :param k: Vector of wavenumber values of size k_size
   :param z: Vector of z values of size z_size
   :param k_size: Size of k vector
   :param z_size: Size of z vector
   :param nonlinear: Whether to return the nonlinear or linear power spectrum
   :returns: Tuple ``(array_out_pk, array_out_pk_cb)`` containing

      - **array_out_pk**: Array of total matter power spectrum P_m(k,z)
      - **array_out_pk_cb**: Array of CDM+baryon power spectrum P_m(k,z)

.. py:function:: get_pk_array(k , z , k_size , z_size , nonlinear)

   Return the total matter power spectrum P_m(k,z) computed with a fast method on a k and z array.
   This function is deprecated. Use get_pk_arrays instead

   Return the total matter power spectrum P_m(k,z) (in Mpc**3)
   for an array of k values (in 1/Mpc) and z values, computed
   using a faster algorithm that with .get_pk(). The output is a
   flattened array index as pk[index_z*k_size+index_k].

   This function requires that the 'ouput' field contains at
   least 'mPk'.

   If 'non linear' is set to a non-linear method in CLASS, this
   function returns either the linear or non-linear power
   spectrum, depending on the argument 'nonlinear'. If 'non
   linear' is not set in CLASS, the argument 'nonlinear' should
   be set to 'False'.

   :param k: Wavenumber array (one-dimensional, size k_size)
   :param z: Redshift array (one-dimensional, size z_size)
   :param k_size: Number of k values
   :param z_size: Number of redshift values
   :param nonlinear: Whether to return the nonlinear or linear power spectrum

.. py:function:: get_pk_cb_array(k , z , k_size , z_size , nonlinear)

   Return the CDM+baryon power spectrum P_cb(k,z) (in Mpc**3)
   for an array of k values (in 1/Mpc) and z values, computed
   using a faster algorithm that with .get_pk_cb(). The output is a
   flattened array index as pk_cb[index_z*k_size+index_k].

   This function requires that the 'ouput' field contains at
   least 'mPk'.

   If 'non linear' is set to a non-linear method in CLASS, this
   function returns either the linear or non-linear power
   spectrum, depending on the argument 'nonlinear'. If 'non
   linear' is not set in CLASS, the argument 'nonlinear' should
   be set to 'False'.

   :param k: Wavenumber array (one-dimensional, size k_size)
   :param z: Redshift array (one-dimensional, size z_size)
   :param k_size: Number of k values
   :param z_size: Number of redshift values
   :param nonlinear: Whether to return the nonlinear or linear power spectrum
Deprecated
^^^^^^^^^^
.. warning::
  These functions should never be used, they are deprecated an will be removed in future releases




.. py:function:: pk(k , z)

   Return the total matter power spectrum P_m(k,z) (in Mpc**3) for a given k (in
   1/Mpc) and z. The function returns the linear power spectrum
   if the user sets 'non_linear' to 'no', and the non-linear
   power spectrum otherwise.
   This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift

.. py:function:: pk_lin(k , z)

   Return the linear total matter power spectrum P_m(k,z).
   This function is deprecated, use pk_lin_at_k_and_z instead

   Return the linear total matter power spectrum P_m(k,z) (in Mpc**3) for a given k (in
   1/Mpc) and z. The function returns the linear power spectrum
   in all cases, independently of what the user sets for 'non_linear'.
   This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift

.. py:function:: pk_cb(k , z)

   Return the CDM+baryon power spectrum P_cb(k,z) (in Mpc**3) for a given k (in
   1/Mpc) and z. The function returns the linear power spectrum
   if the user sets 'non_linear' to 'no', and the non-linear
   power spectrum otherwise.
   This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift

.. py:function:: pk_lin_at_k_and_z(k , z , pk_output , index_pk)

   Gives the linear/numerical nowiggle/analytical nowiggle
   total matter/cdm+b pk (in Mpc**3) for a given k (in 1/Mpc) and z

   .. note::

       there is an additional check that output contains `mPk`,
       because otherwise a segfault will occur

   :param k: Wavenumber
   :param z: Redshift
   :param pk_output: Type of required output spectrum  ("linear", "numerical_nowiggle", "analytical_nowiggle")
   :param index_pk: Whether to retunr the total matter ("m") or CDM+baryon ("cb") power spectrum

.. py:function:: pk_cb_lin(k , z)

   Return the linear CDM+baryon power spectrum P_cb(k,z).
   This function is deprecated, use pk_lin_at_k_and_z instead

   Return the linear CDM+baryon power spectrum P_cb(k,z) (in Mpc**3) for a given k (in
   1/Mpc) and z. The function returns the linear power spectrum
   in all cases, independently of what the user sets for 'non_linear'.
   This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift

.. py:function:: pk_numerical_nw(k , z)

   Return the no-wiggle (smoothed) linear matter power spectrum P_m(k,z).
   This function is deprecated, use pk_lin_at_k_and_z instead

   Return the no-wiggle (smoothed) linear matter power spectrum P_m(k,z) (in Mpc**3) for a given k (in
   1/Mpc) and z. A smoothing algorithm infers this spectrum from the full linear matter power spectrum.
   This function requires that the 'ouput' field contains at least 'mPk', and 'numerical_nowiggle' is set to 'yes'.

   :param k: Wavenumber
   :param z: Redshift

.. py:function:: pk_analytic_nw(k)

   Return an analytic approximation to the no-wiggle linear matter power spectrum P_m(k) at z=0.
   This function is deprecated, use pk_lin_at_k_and_z instead

   Return an analytic approximation to the linear matter power spectrum P_m(k) (in Mpc**3) for a given k (in
   1/Mpc) and at z=0, without BAO features. The calculation is based on the Eisenstein & Hu fitting formulas.
   This function requires that the 'ouput' field contains at least 'mPk', and 'analytic_nowiggle' is set to 'yes'.

   :param k: Wavenumber

.. py:function:: get_pk(k , z , k_size , z_size , mu_size)

   Return the total matter power spectrum P_m(k,z) (in Mpc**3)
   for a 3D array of k values (in 1/Mpc) and z values. The array
   of k values must be indexed as k[index_k,index_z,index_mu],
   the one of z values as z[index_z]. This function is useful in
   the context of likelihoods describing spectroscopic galaxy
   redshift, when there is a different k-list for each redhsift
   and each value of the angle mu between the line-of-sight and
   the measured two-point correlation function. The function
   returns a grid of values for the linear power spectrum if the
   user sets 'non_linear' to 'no', and for the non-linear power
   spectrum otherwise.  This function requires that the 'ouput'
   field contains at least 'mPk'.

   :param k: Wavenumber array indexed as k[index_k,index_z,index_mu]
   :param z: Redshift array indexed as z[index_z]
   :param k_size: Number of k values for each index_z and index_mu
   :param z_size: Number of redshift values
   :param mu_size: Number of k values for each index_k and index_z

.. py:function:: get_pk_lin(k , z , k_size , z_size , mu_size)

   Return the linear total matter power spectrum P_m(k,z) (in
   Mpc**3) for a 3D array of k values (in 1/Mpc) and z
   values. The array of k values must be indexed as
   k[index_k,index_z,index_mu], the one of z values as
   z[index_z]. This function is useful in the context of
   likelihoods describing spectroscopic galaxy redshift, when
   there is a different k-list for each redhsift and each value
   of the angle mu between the line-of-sight and the measured
   two-point correlation function. The function always returns a
   grid of values for the linear power spectrum, independently of
   what the user sets for 'non_linear'.  This function requires
   that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber array indexed as k[index_k,index_z,index_mu]
   :param z: Redshift array indexed as z[index_z]
   :param k_size: Number of k values for each index_z and index_mu
   :param z_size: Number of redshift values
   :param mu_size: Number of k values for each index_k and index_z

.. py:function:: get_pk_cb(k , z , k_size , z_size , mu_size)

   Return the CDM+baryon power spectrum P_m(k,z) (in Mpc**3)
   for a 3D array of k values (in 1/Mpc) and z values. The array
   of k values must be indexed as k[index_k,index_z,index_mu],
   the one of z values as z[index_z]. This function is useful in
   the context of likelihoods describing spectroscopic galaxy
   redshift, when there is a different k-list for each redhsift
   and each value of the angle mu between the line-of-sight and
   the measured two-point correlation function. The function
   returns a grid of values for the linear power spectrum if the
   user sets 'non_linear' to 'no', and for the non-linear power
   spectrum otherwise.  This function requires that the 'ouput'
   field contains at least 'mPk'.

   :param k: Wavenumber array indexed as k[index_k,index_z,index_mu]
   :param z: Redshift array indexed as z[index_z]
   :param k_size: Number of k values for each index_z and index_mu
   :param z_size: Number of redshift values
   :param mu_size: Number of k values for each index_k and index_z

.. py:function:: get_pk_cb_lin(k , z , k_size , z_size , mu_size)

   Return the linear CDM+baryon matter power spectrum P_m(k,z) (in
   Mpc**3) for a 3D array of k values (in 1/Mpc) and z
   values. The array of k values must be indexed as
   k[index_k,index_z,index_mu], the one of z values as
   z[index_z]. This function is useful in the context of
   likelihoods describing spectroscopic galaxy redshift, when
   there is a different k-list for each redhsift and each value
   of the angle mu between the line-of-sight and the measured
   two-point correlation function. The function always returns a
   grid of values for the linear power spectrum, independently of
   what the user sets for 'non_linear'.  This function requires
   that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber array indexed as k[index_k,index_z,index_mu]
   :param z: Redshift array indexed as z[index_z]
   :param k_size: Number of k values for each index_z and index_mu
   :param z_size: Number of redshift values
   :param mu_size: Number of k values for each index_k and index_z

.. py:function:: nonlinear_scale(z , z_size)

   Return the wavenumber associated to the nonlinearity scale for an array of redshifts
   This function is deprecated, use nonlinear_scales() instead

   Return the wavenumber k_nl(z) associated to the nonlinearity
   scale for an array of z_size redshifts. The nonlinearity
   scale is defined and computed within the Halofit or HMcode
   external modules.

   :param z: Array of requested redshifts
   :param z_size: Size of the redshift array

.. py:function:: nonlinear_scale_cb(z , z_size)

   Return the wavenumber k_nl_cb(z) associated to the
   nonlinearity scale (computed using the CDM+baryon spectrum)
   for an array of z_size redshifts. The nonlinearity scale is
   defined and computed within the Halofit or HMcode external
   modules.

   :param z: Array of requested redshifts
   :param z_size: Size of the redshift array
