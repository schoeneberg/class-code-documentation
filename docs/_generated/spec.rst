

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

CMB
^^^


.. py:function:: lensed_cl(lmax , nofail)

   Lensed CMB spectra

   Return a dictionary of the lensed CMB spectra C_l for all modes requested in the 'output' field
   (temperature, polarisation, lensing potential, cross-correlations...)
   This function requires that the 'ouput' field contains at least one of 'tCl', 'pCl', 'lCl', and that 'lensing' is set to 'yes'.
   The returned spectra are all dimensionless.

   If lmax is not passed (default), the spectra are returned up to the maximum multipole that was set through input parameters.
   If lmax is passed, the code first checks whether it is smaller or equal to the maximum multipole that was set through input parameters.
   If it is smaller or equal, the spectra are returned up to lmax.
   If it is larger and nofail=False (default), the function raises an error.
   If it is larger and nofail=True, the functiona asks CLASS to recompute the Cl's up to lmax, and return the result up to lmax.

   :param lmax: Define the maximum l for which the C_l will be returned (inclusively).
   :param nofail: Even if lmax is larger than expected from the user input, check and enforce the computation of the C_l in the lensing module up to lmax.

.. py:function:: raw_cl(lmax , nofail)

   Unlensed CMB spectra

   Return a dictionary of the unlensed CMB spectra C_l for all modes requested in the 'output' field
   (temperature, polarisation, lensing potential, cross-correlations...)
   This function requires that the 'ouput' field contains at least on of 'tCl', 'pCl', 'lCl'.
   The returned C_l's are all dimensionless.

   If lmax is not passed (default), the spectra are returned up to the maximum multipole that was set through input parameters.
   If lmax is passed, the code first checks whether it is smaller or equal to the maximum multipole that was set through input parameters.
   If it is smaller or equal, the spectra are returned up to lmax.
   If it is larger and nofail=False (default), the function raises an error.
   If it is larger and nofail=True, the function asks CLASS to recompute the Cl's up to lmax, and return the result up to lmax.

   :param lmax: Define the maximum l for which the C_l will be returned (inclusively).
   :param nofail: Even if lmax is larger than expected from the user input, check and enforce the computation of the C_l in the harmonic module up to lmax.
Power
^^^^^


.. py:function:: get_pk_all(k , z , nonlinear , cdmbar , z_axis_in_k_arr , interpolation_kind , pk_output , interpolation)

   Return different versions of the power spectrum P_m(k,z) (in Mpc**3)
   for arrays of k values (in 1/Mpc) and z values with arbitrary shape.
   The optional argument nonlinear (already there in old wrapper python/classy.pyx) can be set to True for
   non-linear (default) or False for linear.
   Alternatively, the new optional argument pk_output can be set to 'linear' (default), 'non_linear',
   'numerical_nowiggle' or 'analytical_nowiggle'. Only one of 'nonlinear' and 'pk_output' may be passed;
   passing both raises a CosmoSevereError. If neither is passed, the function behaves as with nonlinear=True:
   it returns the non-linear spectrum where available, and silently falls back to the linear spectrum
   otherwise. An explicit pk_output='non_linear' instead raises an error outside the non-linear regime.
   The optional argument cdmbar can be set to False for total matter (default) or True for CDM+baryon. It makes a difference only in presence of massive neutrinos.
   For multi-dimensional k-arrays, the function assumes that one of the dimensions is the z-axis.
   The optional argument z_axis_in_k_arr specifies the integer position of the z_axis within the n-dimensional k array (default:0).
   This function requires that the 'ouput' field contains at least 'mPk'.
   The function returns a grid of values for the power spectrum, with the same shape as the input k grid.
   The optional argument interpolation controls how P(k,z) is obtained for an array of k values at a given z.
   If interpolation='fast' (default), P(k,z) is evaluated once on CLASS's own internal k grid (at the given z),
   and then interpolated in ln(k) (using interpolation_kind) onto the requested k values: this is fast, but
   the result depends on the resolution of the internal k grid, and k must lie within its range.
   If interpolation='accurate', P(k,z) is instead evaluated within the CLASS C code at every single requested (k,z)
   pair (same method as pk()/pk_cb()/pk_lin()/pk_cb_lin()): this is slower (one CLASS call per point), but
   does not depend on interpolation_kind, matches those scalar functions exactly, and also supports k values
   below the internal grid's minimum (through CLASS's own extrapolation) and k=0.

   :param k: Wavenumber array, arbitrary shape
   :param z: Redshift array, arbitrary shape
   :param nonlinear: Whether to return the non-linear spectrum instead of the linear one. This argument is still understood but it is better to use instead the new argument pk_output. These two arguments are mutually exclusive.
   :param cdmbar: Whether to return the CDM+baryon spectrum instead of the total matter one
   :param z_axis_in_k_arr: Position of the z_axis within the k array
   :param interpolation_kind: Flag for the interpolation kind, to be understood by interp1d() function of scipy.interpolate module
   :param pk_output: Type of requested spectrum: 'linear', 'non_linear', 'numerical_nowiggle' or 'analytical_nowiggle'. Mutually exclusive with nonlinear.

.. py:function:: get_pk_and_k_and_z(nonlinear , only_clustering_species , h_units)

   Return different versions of the power spectrum P(k,z) (in Mpc**3) together with the corresponding list
   k values (in 1/Mpc) and z values. The values are those defined internally in CLASS before interpolation. This function is useful for building interpolators.
   The optional argument nonlinear can be set to True for non-linear (default) or False for non-linear.
   The optional argument only_clustering_species can be set to False for total matter (default) or True for CDM+baryon. It makes a difference only in presence of massive neutrinos.
   The optional argument h_units, set to False by default, can be set to True to have P(k,z) in (Mpc/h)**3 and k in (h/Mpc).
   This function requires that the 'ouput' field contains at least 'mPk'.
   The function returns a 2D grid of values for the power spectrum.

   :param nonlinear: Whether to return the non-linear spectrum instead of the linear one
   :param only_clustering_species: Whether to return the CDM+baryon spectrum instead of the total matter one
   :param h_units: Whether to use Mpc/h and h/Mpc units instead of Mpc and 1/Mpc
   :returns pk: Grid of power spectrum indexed as pk[index_k, index_z]
   :returns k: Vector of wavenumbers indexed as k[index_k]
   :returns z: Vector of redshifts indexed as k[index_z]

.. py:function:: pk_tilt(k , z)

   Return the logarithmic slope of the linear matter power
   spectrum, d ln P / d ln k (dimensionless), at a given
   wavenumber k (units of 1/Mpc) and redshift z.

   This function requires that the 'ouput' field contains at
   least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift
Primary
^^^^^^^


.. py:function:: sigma(R , z , h_units)

   Return sigma, the root mean square (rms) of the relative density fluctuation of
   total matter (dimensionless) in spheres of radius R at redshift z. If R= 8 h/Mpc this will be the usual sigma8(z).
   If the user passes a single value of R and z, the function returns sigma(R,z).
   If the use rpasses an array of R and/or z values, the function sets the shape of the returned grid of sigma(R,z) accordingly.

   If h_units = False (default), R is in unit of Mpc and sigma8 is obtained for R = 8/h.
   If h_units = True, R is in unit of Mpc/h and sigma8 is obtained for R = 8.

   This function requires that the 'ouput' field contains at
   least 'mPk' and that 'P_k_max_h/Mpc' or 'P_k_max_1/Mpc' are
   such that k_max is bigger or equal to 1 h/Mpc.

   :param R: Radius of the spheres in which the rms is computed (single value or array)
   :param z: Redshift (single value or array)
   :param h_units: Whether to use Mpc/h instead of Mpc for R

.. py:function:: sigma_cb(R , z , h_units)

   Return sigma_cb, the root mean square (rms) of the relative density fluctuation of
   CDM+baryon (dimensionless) in spheres of radius R at redshift z. If R= 8 h/Mpc this will be the usual sigma8_cb(z).
   If the user passes a single value of R and z, the function returns sigma_cb(R,z).
   If the user passes an array of R and/or z values, the function sets the shape of the returned grid of sigma_cb(R,z) accordingly.

   If h_units = False (default), R is in unit of Mpc and sigma8_cb is obtained for R = 8/h.
   If h_units = True, R is in unit of Mpc/h and sigma8_cb is obtained for R = 8.

   This function requires that the 'ouput' field contains at
   least 'mPk' and that 'P_k_max_h/Mpc' or 'P_k_max_1/Mpc' are
   such that k_max is bigger or equal to 1 h/Mpc.

   :param R: Radius of the spheres in which the rms is computed (single value or array)
   :param z: Redshift (single value or array)
   :param h_units: Whether to use Mpc/h instead of Mpc for R
Density
^^^^^^^


.. py:function:: density_cl(lmax , nofail)

   C_l spectra of density and lensing

   Return a dictionary of the spectra C_l of large scale
   structure observables, that is, density (e.g. from galaxy number count)
   and lensing potential (related to cosmic shear), for all the
   reshift bins defined by the user in input. If CMB temperature
   was also requested, this function also returns the
   density-temperature and lensing-temperature cross-correlation
   spectra.
   This function requires that the 'ouput' field contains at least one of 'dCl', 'sCl'.
   The returned spectra are all dimensionless.

   If lmax is not passed (default), the spectra are returned up to the maximum multipole that was set through input parameters.
   If lmax is passed, the code first checks whether it is smaller or equal to the maximum multipole that was set through input parameters.
   If it is smaller or equal, the spectra are returned up to lmax.
   If it is larger and nofail=False (default), the function raises an error.
   If it is larger and nofail=True, the functiona asks CLASS to recompute the Cl's up to lmax, and return the result up to lmax.

   :param lmax: Define the maximum l for which the C_l will be returned (inclusively).
   :param nofail: Even if lmax is larger than expected from the user input, check and enforce the computation of the C_l in the lensing module up to lmax.
Other functions
^^^^^^^^^^^^^^^


.. py:function:: scale_independent_growth_factor(z)

   Return the scale-independent growth factor D(z) for CDM
   perturbations (dimensionless).  CLASS finds this quantity by
   solving the background equation D'' + a H D' + 3/2 a^2 
   ho_M
   D = 0, where ' stands for a derivative w.r.t conformal time. D
   is normalized to 1 today. By default, in this equation, rho_M
   is obtained by summing over baryons and cold dark matter
   (possibly including interacting CDM), but not over
   rho_ncdm. This means that in models with massive neutrinos D
   is a approximation for the growth factor in the small-scale
   (large-k) limit (the limit in which neutrinos free stream).

   :param z: Desired redshift

.. py:function:: scale_independent_growth_factor_f(z)

   Return the scale-independent growth rate f(z) = (d ln D / d ln
   a) for CDM perturbations (dimensionless). CLASS finds D by
   solving the background equation D'' + a H D' + 3/2 a^2 
   ho_M
   D = 0, where ' stands for a derivative w.r.t conformal
   time. By default, in this equation, rho_M is obtained by
   summing over baryons and cold dark matter (possibly including
   interacting CDM), but not over rho_ncdm. This means that in
   models with massive neutrinos f is a approximation for the
   growth rate in the small-scale (large-k) limit (the limit in
   which neutrinos free stream).

   :param z: Desired redshift

.. py:function:: scale_dependent_growth_factor_f(k , z , h_units , nonlinear)

   Return the scale-dependent growth rate for total matter perturbations (dimensionless):

   f(k,z) = (d ln delta_m / d ln a)

   The growth rate is actually inferred from the matter power
   spectrum rather than from the delta_m perturbation, as:

   f(k,z)= 1/2 * [d ln P_m(k,a) / d ln a] = - 0.5 * (1+z) * [d ln P_m(k,z) / d z]

   where P_m(k,z) is the total matter power spectrum. This is
   evaluated using a numerical derivative computed with the
   function UnivariateSpline of the module scipy.interpolate
   (with option s=0 in UnivariateSpline).

   If h_units = False (default), k is in unit of 1/Mpc.
   If h_units = True, k is in unit of h/Mpc.

   If nonlinear=False (default), estimate f from the linear power spectrum.
   If nonlinear=True, estimate f from the non-linear power spectrum.

   This function requires that the 'ouput' field contains at
   least 'mPk'. It also requires that the user asks for P(k,z) at redshifts
   larger than 0, or sets 'z_max_pk' to a non-zero value.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: scale_dependent_growth_factor_f_cb(k , z , h_units , nonlinear)

   Return the scale-dependent growth rate for CDM+baryon perturbations (dimensionless):

   f(k,z) = (d ln delta_cb / d ln a)

   The growth rate is actually inferred from the matter power
   spectrum rather than from the delta_cb perturbation, as:

   f(k,z)= 1/2 * [d ln P_cb(k,a) / d ln a] = - 0.5 * (1+z) * [d ln P_cb(k,z) / d z]

   where P_cb(k,z) is the CDM+baryon power spectrum. This is
   evaluated using a numerical derivative computed with the
   function UnivariateSpline of the module scipy.interpolate
   (with option s=0 in UnivariateSpline).

   If h_units = False (default), k is in unit of 1/Mpc.
   If h_units = True, k is in unit of h/Mpc.

   If nonlinear=False (default), estimate f from the linear power spectrum.
   If nonlinear=True, estimate f from the non-linear power spectrum.

   This function requires that the 'ouput' field contains at
   least 'mPk'. It also requires that the user asks for P(k,z) at redshifts
   larger than 0, or sets 'z_max_pk' to a non-zero value.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: scale_dependent_growth_factor_D(k , z , h_units , nonlinear)

   Return the scale-dependent growth factor D for total matter perturbations (dimensionless).

   The growth factor is actually inferred from the matter power
   spectrum rather than from the delta_m perturbation, as:

   D(k,z) = sqrt[ P_m(k,z)/P_m(k,0) ]

   where P_m(k,z) is the total matter power spectrum.

   If h_units = False (default), k is in unit of 1/Mpc.
   If h_units = True, k is in unit of h/Mpc.

   If nonlinear=False (default), estimate f from the linear power spectrum.
   If nonlinear=True, estimate f from the non-linear power spectrum.

   This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: scale_dependent_growth_factor_D_cb(k , z , h_units , nonlinear)

   Return the scale-dependent growth factor D_cb for CDM+baryon perturbations (dimensionless).

   The growth factor is actually inferred from the matter power
   spectrum rather than from the delta_m perturbation, as:

   D_cb(k,z) = sqrt[ P_cb(k,z)/P_cb(k,0) ]

   where P_cb(k,z) is the total matter power spectrum.

   If h_units = False (default), k is in unit of 1/Mpc.
   If h_units = True, k is in unit of h/Mpc.

   If nonlinear=False (default), estimate f from the linear power spectrum.
   If nonlinear=True, estimate f from the non-linear power spectrum.

   This function requires that the 'ouput' field contains at least 'mPk'.

   :param k: Wavenumber
   :param z: Redshift
   :param h_units: Whether to pass k in units of h/Mpc instead of 1/Mpc
   :param nonlinear: Whether to compute f from the non-linear power spectrum instead of the linear one

.. py:function:: effective_f_sigma8_spline(z , Nz)

   Return the growth rate f(k,z) estimated near k = 8 h/Mpc and multiplied by
   sigma8(z) (dimensionless). The product is actually directly inferred from sigma(R,z) as:

   sigma8(z) * f(k=8h/Mpc,z) = d sigma8 / d ln a = - (d sigma8 / dz)*(1+z)

   The derivative is inferred from a cubic spline method with Nz
   points, using the CubicSpline().derivative() method of the
   scipy.interpolate module (Nz=20 by default).

   The input z can be a single value or an array of values. The
   output has the same shape.

   :param z: Redshift (single value or array)
   :param Nz: Number of samples for the spline method

.. py:function:: nonlinear_scales(z , z_size)

   nonlinear_scales(z, z_size)

   Return the nonlinear scale for all the redshift specified in z, of size
   z_size

   :param z: Array of requested redshifts
   :param z_size: Size of the redshift array
   :returns k_nl: Nonlinear scale inferred from total matter spectrum
   :returns k_cb: Nonlinear scale inferred from CDM+baryon spectrum

.. py:function:: nonlinear_scale_cb(z , z_size)

   Return the wavenumber k_nl_cb(z) associated to the
   nonlinearity scale (computed using the CDM+baryon spectrum)
   for an array of z_size redshifts. The nonlinearity scale is
   defined and computed within the Halofit or HMcode external
   modules.

   :param z: Array of requested redshifts
   :param z_size: Size of the redshift array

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
   :returns array_out_pk: Array of total matter power spectrum P_m(k,z)
   :returns array_out_pk_cb: Array of CDM+baryon power spectrum P_m(k,z)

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
