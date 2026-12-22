from django.db import migrations, models


class Migration(migrations.Migration):
    """Add currency handling fields to ItineraryItem.

    This migration introduces ``price_currency`` (USD/INR) and ``price_converted``
    which indicate the original currency of ``estimated_entry_cost`` and
    ``estimated_transport_cost`` and whether the stored amount has already been
    converted to INR.
    """

    dependencies = [
        ('itinerary', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='itineraryitem',
            name='price_currency',
            field=models.CharField(
                max_length=5,
                choices=[('USD', 'USD'), ('INR', 'INR')],
                default='USD',
                help_text='Original currency of the price fields',
            ),
        ),
        migrations.AddField(
            model_name='itineraryitem',
            name='price_converted',
            field=models.BooleanField(
                default=False,
                help_text='True if the stored costs have been converted to INR',
            ),
        ),
    ]

