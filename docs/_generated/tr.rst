

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Spectra
^^^^^^^


.. py:function:: get_transfer_and_k_and_z(output_format , h_units)

   Return a grid of transfer function of various density and/or velocity perturbations :math:`T_i(k,z)` arranged in a dictionary, together with the corresponding list of :math:`k` values (in 1/Mpc) and :math:`z` values. The values are those defined internally in CLASS before interpolation. This function is useful for building interpolators.

   The optional argument ``output_format`` can be set to ``'class'`` (default) or ``'camb'``. With ``output_format='class'``, all transfer functions will be normalised to initial curvature perturbation :math:`\mathcal{R}=1`` at initial time and are dimensionless. With ``output_format='camb'``, they are normalised to initial curvature perturbation :math:`\mathcal{R} = -1/k^2` like in CAMB, and they have units of `\mathrm{Mpc}^2`.
   When sticking to ``output_format='class'``, you also get the newtonian metric fluctuations :math:`\Phi` and :math:`\Psi`.

   .. hint ::
     If you set the CLASS input parameter ``extra_metric_transfer_functions`` to ``'yes'``,
     you get additional metric fluctuations in the synchronous and N-body gauges.
     The optional argument ``h_units``, set to ``False`` by default, can be set to ``True`` to have ``k`` in (h/Mpc).

   .. note ::
     This function requires that the ``ouput`` field contains at least one of ``'dTk'`` (for density transfer functions) or ``'vTk'`` (for velocity transfer functions). With ``output_format='camb'``, ``'dTk'`` must be in the input: the CAMB format only outputs density transfer functions.

   The function returns a dictionary with, for each species, a 2D grid of transfer functions.
   For simplicity, this functions can only handle scalar modes, and assumes that the user asked for a single type of initial conditions.

   :param output_format: Format transfer functions according to 'class' or 'camb' convention
   :param h_units: Whether to use h/Mpc units for k instead of 1/Mpc
   :returns: Tuple ``(tk, k, z)`` containing

      - **tk**: Dictionary containing all transfer functions. For instance, the grid of values of ``'d_c'`` (= delta_cdm) is available in ``tk['d_c']`` All these grids are indexed as ``[index_k,index,z]``, for instance ``tk['d_c'][index_k,index,z]``
      - **k**: Vector of wavenumbers indexed as ``k[index_k]``
      - **z**: Vector of redshifts indexed as ``z[index_z]``

.. py:function:: get_Weyl_pk_and_k_and_z(nonlinear , h_units)

   Return the power spectrum of the perturbation :math:`[k^2 \cdot (\Phi+Psi)/2](k,z)`, where :math:`(\Phi+\Psi)/2` is the Weyl potential transfer function, together with the corresponding list of k values (in 1/Mpc) and z values. The values are those defined internally in CLASS before interpolation. This function is useful for building interpolators.

   Note that this function first gets :math:`P(k,z)` and then corrects the output
   by the ratio of transfer functions :math:`[k^2(\Phi+\Psi)/d_m]^2`.

   The optional argument ``nonlinear`` can be set to ``True`` for non-linear (default) or ``False`` for non-linear.
   The optional argument ``h_units``, set to ``False`` by default, can be set to ``True`` to have k in (h/Mpc).

   The function returns a 2D grid of values for the Weyl potential.

   .. note ::
     This function requires that the ``output`` field contains at least one of ``mTk`` or ``vTk``.

   :param nonlinear: Whether to return the non-linear spectrum instead of the linear one
   :param h_units: Whether to use Mpc/h and h/Mpc units instead of Mpc and 1/Mpc
   :returns: Tuple ``(Weyl_pk, k, z)`` containing

      - **Weyl_pk**: Grid of Weyl_pk indexed as ``Weyl_pk[index_k, index_z]``
      - **k**: Vector of wavenumbers indexed as ``k[index_k]``
      - **z**: Vector of redshifts indexed as ``z[index_z]``
Getters
^^^^^^^


.. py:function:: get_perturbations(return_copy)

   Return a dictionary of lists of transfer functions at all
   times (dimensionless). There is a dictionary for each
   requested mode in the list ``scalars``, ``vectors``, ``tensors``, containing
   a list for each wavenumber requested by the user with the input
   parameter ``k_output_values`` (units of 1/Mpc). For instance,
   ``perturbations['scalars'][0]`` could be one of the dictionaries.

   For each requested mode and wavenumber, the name and list of
   quantities in the returned dictionary are defined in CLASS, in
   ``perturbations_output_titles()`` and ``perturbations_output_data()``,
   sticking to the ``'class'`` format. The keys of the dictionary
   refer to wavnumbers ``'k (h/Mpc)'``, photon density fluctuations ``'d_g'``,
   etc., baryon velocity perturbations ``'t_b'``, etc., and metric
   perturbations. For each key, the dictionary contains an array
   of values corresponding to each sampled value of time. An
   example of such array would be:

   ``perturbations['scalars'][0]['d_g']``

   Do not enable ``return_copy=False`` unless you know exactly what
   you are doing.  This will mean that you get access to the
   direct C pointers inside CLASS.  That also means that if CLASS
   is deallocated, your perturbations array will become invalid.

   .. note ::

     This function requires setting ``output`` to somethings, for instance ``tCl`` or ``mPk``.

   :param return_copy: Whether to return an exact copy of a memory area defined by C pointers inside CLASS

.. py:function:: get_primordial

   Return the primordial scalar spectrum, and possibly the
   primordial tensor spectrum if ``modes`` includes ``t``.  The name
   and list of quantities in the returned dictionary are defined
   in CLASS, in ``primordial_output_titles()`` and
   ``primordial_output_data()``.  The keys are ``k [1/Mpc]``,
   ``P_scalar(k)`` and possibly ``P_tensor(k)``. For each key, the
   dictionary contains a list of values corresponding to each
   sampled wavenumber.

   .. note ::

     This function requires that ``output`` is set to something, e.g. ``tCl`` or ``mPk``.


.. py:function:: get_sources

   Return the source functions stored in the perturbation module at all sampled ``(k, tau)``

   After integrating all perturbations (more precisely, all
   transfer functions) over time, the CLASS perturbation module
   stores a list of the most important combinations of them on a
   grid of ``(k,tau)`` values. This includes the combinations used
   later to compute the CMB and LSS observables. This function
   retrieves these source functions directly from the CLASS
   structure ``perturbations``, and returns them together with the
   values of k and tau at which they are sampled.

   The output is a dictionary whose keys belong to the list:

   - ``p`` for the CMB polarization source
   - ``phi`` for the metric fluctuation phi of the Newtonian gauge
   - ``phi_plus_psi`` for the metric fluctuation :math:`\Phi+\Psi` of the Newtonian gauge
   - ``phi_prime`` for the metric fluctuation :math:`\Phi'` of the Newtonian gauge
   - ``psi`` for the metric fluctuation :math:`\Psi` of the Newtonian gauge
   - ``H_T_Nb_prime`` for the metric fluctuation :math:`H_T'` of the Nboisson gauge
   - ``k2gamma_Nb`` for the :math:`k^2 \gamma` of the Nboisson gauge
   - ``h`` for the metric fluctuation :math:`h` of the synchronous gauge
   - ``h_prime``  for the metric fluctuation :math:`h'` of the synchronous gauge
   - ``eta`` for the metric fluctuation :math:`\eta` of the synchronous gauge
   - ``eta_prime``  for the metric fluctuation :math:`\eta'` of the synchronous gauge
   - ``delta_tot``  for the total density fluctuation
   - ``delta_m`` for the non-relativistic density fluctuation
   - ``delta_cb`` for the CDM+baryon density fluctuation
   - ``delta_g`` for the photon density fluctuation
   - ``delta_b`` for the baryon density fluctuation
   - ``delta_cdm`` for the CDM density fluctuation
   - ``delta_idm`` for the interacting DM density fluctuation
   - ``delta_dcdm`` for the decaying DM density fluctuation
   - ``delta_fld`` for the fluid density fluctuation
   - ``delta_scf`` for the scalar field density fluctuation
   - ``delta_dr`` for the decay radiation density fluctuation
   - ``delta_ur`` for the ultra-relativistic density fluctuation
   - ``delta_idr`` for the interacting dark radiation density fluctuation
   - ``delta_ncdm[i]`` for the ``ncdm[i]`` density fluctuation
   - ``theta_tot`` for the total velocity divergence
   - ``theta_m`` for the non-relativistic velocity divergence
   - ``theta_cb`` for the CDM+baryon velocity divergence
   - ``theta_g`` for the photon velocity divergence
   - ``theta_b`` for the baryon velocity divergence
   - ``theta_cdm`` for the CDM velocity divergence
   - ``theta_idm`` for the interacting DM velocity divergence
   - ``theta_dcdm`` for the decaying DM velocity divergence
   - ``theta_fld`` for the fluid velocity divergence
   - ``theta_scf`` for the scalar field velocity divergence
   - ``theta_dr`` for the decayt radiation velocity divergence
   - ``theta_ur`` for the ultra-relativistic velocity divergence
   - ``theta_ncdm[i]`` for the ``ncdm[i]`` velocity divergence

   The list of actual keys in the returned dictionary depends on
   what the user requested in the ``output`` field.

   For each key, the returned dictionary contains an array of sources, indexed as:

   ``sources['key'][index_k][index_tau]``

   :returns: Tuple ``(sources, numpy array, numpy array)`` containing

      - **sources**: Dictionary containing the source functions sources['key'][index_k][index_tau] (dimensionless)
      - **numpy array**: Array of k values (units of 1/Mpc)
      - **numpy array**: Array of tau values (units of Mpc)

.. py:function:: get_transfer(z , output_format , mode)

   Return a dictionary of transfer functions at all wavenumbers
   and at redshift z, for the scalar modes (default) or the vector
   modes. Within a mode, the dictionary is organised by initial
   condition suffix if more than one initial condition was
   requested (e.g. through ``ic`` for scalars or ``ic_v`` for vectors).

   The name and list
   of quantities in the returned dictionary are defined in CLASS,
   in ``perturbations_output_titles()`` and
   ``perturbations_output_data()``, using either the ``class`` format
   (default) or ``camb`` format. The keys of the dictionary refer
   to wavenumbers ``k (h/Mpc)``, and in ``class`` format, to photon density
   fluctuations '``d_g``, etc., baryon velocity perturbations ``t_b``, etc.,
   and metric perturbations. In ``camb`` format, besides
   wavenumbers ``k (h/Mpc)``, the returned transfer functions are
   ``-T_g/k2``, etc.  For each key, the dictionary contains an
   array of values corresponding to each sampled value of
   wavenumber.

   .. note ::
     This function works if ``output`` contains at least ``mTk`` for
     density transfer function, ``vTk`` for (scalar) velocity transfer
     functions, and/or ``wTk`` for vector velocity transfer functions.
     To get the transfer functions at some z>0, the user
     must set ``z_pk`` or ``z_max_pk`` to a value equal or bigger to
     the requested one.

   :param z: Redshift (0 by default)
   :param output_format: Output format, one of 'class' (default) or 'camb'
   :param mode: 'scalar' (default) or 'vector' for the transfer functions of that mode only, or 'all' for a dictionary {'scalar': {...}, 'vector': {...}} with each mode requested through 'modes'
