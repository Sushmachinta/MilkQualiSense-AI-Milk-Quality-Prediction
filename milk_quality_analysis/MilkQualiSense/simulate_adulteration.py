import pandas as pd
import numpy as np

def simulate_adulteration():
    # Load original data to get realistic baselines for "Pure" milk
    try:
        df = pd.read_csv('static/Models/milknew.csv')
    except FileNotFoundError:
        print("Error: milknew.csv not found. Please ensure it is in static/Models/")
        return

    # Filter for High Quality as a proxy for "Pure" baseline, though purely it might not be perfect, 
    # it's the best starting point we have.
    pure_df = df[df['Grade'] == 'high'].copy() 
    
    # If not enough high quality data, take random samples from all and adjust
    if len(pure_df) < 100:
        pure_df = df.sample(n=300, replace=True)

    generated_data = []

    # 1. Pure Milk (Class: Pure)
    # We take the existing data and add slight noise to create more samples
    for _, row in pure_df.iterrows():
        sample = row.copy()
        # Add tiny noise to avoid duplicates
        sample['pH'] += np.random.normal(0, 0.05)
        sample['Temprature'] += np.random.normal(0, 1)
        sample['Fat '] += np.random.normal(0, 0.05) 
        sample['Colour'] = int(sample['Colour']) # Keep integer
        sample['Target'] = 'Pure'
        generated_data.append(sample)

    # 2. Water Adulteration (Class: Water)
    # Effect: Lower Fat, Lower Turbidity (diluted), Density drops (not in dataset but implied by Fat/Solids), pH tends towards neutral (7.0)
    for _, row in pure_df.sample(n=200, replace=True).iterrows():
        sample = row.copy()
        dilution_factor = np.random.uniform(0.1, 0.3) # 10-30% water
        
        sample['Fat '] = sample['Fat '] * (1 - dilution_factor) # Fat decreases
        sample['Turbidity'] = 0 # Water reduces turbidity significantly
        # pH moves towards 7.0 (neutral water)
        if sample['pH'] < 7.0:
            sample['pH'] += np.random.uniform(0.1, 0.3)
        elif sample['pH'] > 7.0:
            sample['pH'] -= np.random.uniform(0.1, 0.3)
            
        sample['Target'] = 'Water'
        generated_data.append(sample)

    # 3. Detergent Adulteration (Class: Detergent)
    # Effect: High pH (alkaline), Turbidity increases (frothy), Taste might be bad (0)
    for _, row in pure_df.sample(n=200, replace=True).iterrows():
        sample = row.copy()
        sample['pH'] += np.random.uniform(1.5, 3.0) # Drastic increase in pH (e.g. 8.5+)
        if sample['pH'] > 14: sample['pH'] = 14
        
        sample['Turbidity'] = 1 # Frothy
        sample['Taste'] = 0 # Bad taste
        sample['Fat '] -= np.random.uniform(0.1, 0.5) # Detergent emulsifies fat
        
        sample['Target'] = 'Detergent'
        generated_data.append(sample)

    # 4. Urea Adulteration (Class: Urea)
    # Effect: Used to boost usage, often minimal change to physical appearance but tastes bad.
    # In real labs, tested chemically. Here we simulate: slightly higher pH, Bad Taste.
    for _, row in pure_df.sample(n=200, replace=True).iterrows():
        sample = row.copy()
        sample['Taste'] = 0 # Bitter
        sample['Odor'] = 0 
        sample['Target'] = 'Urea'
        generated_data.append(sample)

    # 5. Starch/Sugar (Class: Starch)
    # Effect: Increases solids (not in dataset explicitly), but prevents density drop.
    # Often masks water. High Turbidity.
    for _, row in pure_df.sample(n=200, replace=True).iterrows():
        sample = row.copy()
        sample['Turbidity'] = 1 # Thickens
        sample['Temprature'] += np.random.normal(0, 2) # Random fluctuation
        sample['Target'] = 'Starch'
        generated_data.append(sample)

    # Convert to DataFrame
    new_df = pd.DataFrame(generated_data)
    
    # Save
    new_df.to_csv('static/Models/adulteration_dataset.csv', index=False)
    print(f"Generated adulteration dataset with {len(new_df)} samples.")

if __name__ == "__main__":
    simulate_adulteration()
