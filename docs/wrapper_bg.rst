Background functions
--------------------

Cosmic distances are defined as usual, i.e.

.. math::
   \begin{aligned}
   D_c(z) &= \int_0^z \frac{\mathrm{d}x}{H(x)} \\
   D_M(z) &= \sin_K(D_c(z)) \equiv \left\{\begin{array}{lr} D_c(z), & \text{for } K=0\\
        \sin(\sqrt{K}D_c(z))/\sqrt{K}, & \text{for } K>0\\
        \sinh(\sqrt{-K}D_c(z))/\sqrt{-K}, & \text{for } K<0
        \end{array}\right. \\
   D_A(z) &= D_M(z) / (1+z) \\
   D_L(z) &= D_M(z) \cdot (1+z)
   \end{aligned}

We also compute the angular diameter distance between two redshifts, see :py:attr:`angular_distance_from_to` for more details in that case.

.. include:: _generated/bg.rst
