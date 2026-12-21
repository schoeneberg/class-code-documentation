

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Other functions
^^^^^^^^^^^^^^^


.. py:function:: which_wrapper

   Print a message identifying which wrapper this classy is built on.

.. py:function:: scale_independent_f_sigma8(z)

   Return the scale-independent growth rate f(z) multiplied by
   sigma8(z) (dimensionless). The scale-independent growth rate
   f(z) is inferred from the scale-independent growth factor
   D(z), itself obtained by solving a background equation.

   :param z: Redshift (single value or array)

.. py:function:: effective_f_sigma8(z , z_step)

   Return the growth rate f(k,z) estimated near k = 8 h/Mpc and multiplied by
   sigma8(z) (dimensionless). The product is actually directly inferred from sigma(R,z) as:

   sigma8(z) * f(k=8h/Mpc,z) = d sigma8 / d ln a = - (d sigma8 / dz)*(1+z)

   In the general case the quantity (d sigma8 / dz) is inferred
   from the two-sided finite difference between z+z_step and
   z-z_step. For z < z_step the step is reduced progressively
   down to z_step/10 while sticking to a double-sided
   derivative. For z< z_step/10 a single-sided derivative is used
   instead. (default: z_step=0.1)

   The input z can be a single value or an array of values. The
   output has the same shape.

   :param z: Redshift (single value or array)
   :param z_step: Step in redshift space for the finite difference method

.. py:function:: get_derived_parameter(name)

   Return a single derived parameter value

   Function similar to get_current_derived_parameters(), but taking a single parameter
   name (instead of a list of names) and returning directly its single value. The full
   list of accepted parameters is defined and documented in get_current_derived_parameters()

   :param name: A single name among those accepted by get_current_derived_parameters()

.. py:function:: nonlinear_scale(z , z_size)

   Return the wavenumber associated to the nonlinearity scale for an array of redshifts
   This function is deprecated, use nonlinear_scales() instead

   Return the wavenumber k_nl(z) associated to the nonlinearity
   scale for an array of z_size redshifts. The nonlinearity
   scale is defined and computed within the Halofit or HMcode
   external modules.

   :param z: Array of requested redshifts
   :param z_size: Size of the redshift array

.. py:function:: spectral_distortion_amplitudes

   Return the spectral distortion amplitude for each distorsion
   type g, mu, y, and residuals. The number of outputs beyond (g,
   mu, y) is the number of PCA components requested by the user
   using the input parameteer 'sd_PCA_size'

   This function requires that the 'ouput' field contains at least 'Sd'.


.. py:function:: spectral_distortion

   Return the shape of the total spectral distortion (units of
   10^26 W m^-2 Hz^-1 sr^-1) as a function of frequency (units of
   GHz).

   This function requires that the 'ouput' field contains at least 'Sd'.

   :returns sd_nu: Array of frequencies nu/[1 GHz] (units of GHz)
   :returns sd_amp: Array of total spectral distortion at these frequencies (units of 10^26 W m^-2 Hz^-1 sr^-1)
