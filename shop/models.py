from django.db import models


class MaterialType(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.TextField(unique=True)
    defect_rate = models.FloatField()

    class Meta:
        managed = False
        db_table = 'material_type'


class PartnerType(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.TextField(unique=True)

    class Meta:
        managed = False
        db_table = 'partner_type'


class ProductType(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.TextField(unique=True)
    coefficient = models.FloatField()

    class Meta:
        managed = False
        db_table = 'product_type'


class Partner(models.Model):
    id = models.AutoField(primary_key=True)
    partner_type = models.ForeignKey(PartnerType, models.DO_NOTHING)
    name = models.TextField()
    director = models.TextField()
    email = models.TextField()
    phone = models.TextField()
    address = models.TextField()
    inn = models.TextField()
    rating = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'partner'


class Product(models.Model):
    id = models.AutoField(primary_key=True)
    product_type = models.ForeignKey(ProductType, models.DO_NOTHING)
    name = models.TextField()
    article = models.IntegerField(unique=True)
    min_price = models.FloatField()

    class Meta:
        managed = False
        db_table = 'product'


class PartnerProduct(models.Model):
    id = models.AutoField(primary_key=True)
    product = models.ForeignKey(Product, models.DO_NOTHING)
    partner = models.ForeignKey(Partner, models.DO_NOTHING)
    quantity = models.IntegerField()
    sale_date = models.TextField()

    class Meta:
        managed = False
        db_table = 'partner_product'